from contextlib import asynccontextmanager
from threading import Lock
from uuid import uuid4

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from langgraph.types import Command

from core.config import settings
from core.schemas import IncidentRequest, ApprovalRequest
from workflows.checkpoint import create_workflow


workflow_lock = Lock()


@asynccontextmanager
async def lifespan(app: FastAPI):

    workflow, connection = create_workflow()

    app.state.workflow = workflow

    yield

    connection.close()


app = FastAPI(
    title="AgentOps AI",
    description="Intelligent incident investigation platform",
    version="1.0.0",
    lifespan=lifespan
)


def get_config(incident_id: str) -> dict:

    return {
        "configurable": {
            "thread_id": incident_id
        },
        "recursion_limit": (
            settings.max_agent_iterations * 10 + 10
        )
    }


def format_result(result: dict) -> dict:

    if result.get("__interrupt__"):

        return {
            "status": "awaiting_approval",
            "incident_id": result["incident_id"],
            "approval_request": (
                result["__interrupt__"][0].value
            )
        }

    return {
        "status": result.get("status"),
        "incident_id": result.get("incident_id"),
        "report": result.get("final_report")
    }


@app.get("/health")
def health():

    return {"status": "UP"}


@app.post("/incidents")
def create_incident(request: IncidentRequest):

    incident_id = str(uuid4())

    initial_state = {
        "incident_id": incident_id,
        **request.model_dump(),
        "iteration": 0,
        "tool_calls": 0,
        "findings": [],
        "execution_history": []
    }

    with workflow_lock:

        result = app.state.workflow.invoke(
            initial_state,
            config=get_config(incident_id)
        )

    return format_result(result)


@app.get("/incidents/{incident_id}")
def get_incident(incident_id: str):

    with workflow_lock:

        snapshot = app.state.workflow.get_state(
            get_config(incident_id)
        )

    if not snapshot.values:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return {
        "incident_id": incident_id,
        "status": (
            "awaiting_approval"
            if snapshot.next == ("approval",)
            else snapshot.values.get("status")
        ),
        "state": snapshot.values,
        "pending_nodes": snapshot.next
    }


@app.post("/incidents/{incident_id}/approval")
def approve_incident(
    incident_id: str,
    request: ApprovalRequest
):

    config = get_config(incident_id)

    with workflow_lock:

        snapshot = app.state.workflow.get_state(config)

        if not snapshot.values:
            raise HTTPException(
                status_code=404,
                detail="Incident not found"
            )

        if snapshot.next != ("approval",):
            raise HTTPException(
                status_code=409,
                detail="Incident is not awaiting approval"
            )

        result = app.state.workflow.invoke(
            Command(resume=request.approved),
            config=config
        )

    return format_result(result)