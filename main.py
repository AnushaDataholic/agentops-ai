import json
from uuid import uuid4

from langgraph.types import Command
from dotenv import load_dotenv
from observability.logging import configure_logging

configure_logging()
load_dotenv()

from workflows.checkpoint import create_workflow
from core.config import settings


def main():

    workflow, connection = create_workflow()

    incident_id = str(uuid4())

    config = {
        "configurable": {
            "thread_id": incident_id
        },
        "recursion_limit": (
            settings.max_agent_iterations * 10 + 10
        )
    }

    initial_state = {
        "incident_id": incident_id,
        "service": "order-service",
        "description": (
            "Order Management service is returning "
            "HTTP 500 errors and experiencing high latency."
        ),
        "iteration": 0,
        "tool_calls": 0,
        "findings": [],
        "execution_history": []
    }

    try:

        print("\nStarting incident investigation...\n")

        result = workflow.invoke(
            initial_state,
            config=config
        )

        if result.get("__interrupt__"):

            approval_request = result["__interrupt__"][0]

            print("\nApproval required:")
            print(json.dumps(
                approval_request.value,
                indent=2
            ))

            decision = input(
                "\nApprove remediation? (yes/no): "
            ).strip().lower()

            result = workflow.invoke(
                Command(resume=decision == "yes"),
                config=config
            )

        print("\nFinal Incident Report:\n")

        print(json.dumps(
            result.get("final_report", result),
            indent=2,
            default=str
        ))

    finally:
        connection.close()


if __name__ == "__main__":
    main()