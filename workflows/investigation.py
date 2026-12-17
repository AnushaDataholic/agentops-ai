from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt

from core.state import IncidentState

from agents.supervisor import supervisor_agent
from agents.log_analyzer import log_agent
from agents.metrics_analyzer import metrics_agent
from agents.knowledge_agent import knowledge_agent
from agents.root_cause import root_cause_agent
from agents.critic import critic_agent
from agents.remediation import remediation_agent

from workflows.routing import (
    route_task,
    route_review,
    route_approval
)


def approval_node(state: IncidentState) -> dict:

    decision = interrupt({
        "incident_id": state["incident_id"],
        "service": state["service"],
        "analysis": state["root_cause"],
        "message": "Approve sandbox remediation?"
    })

    approved = decision is True

    return {
        "approved": approved,
        "status": (
            "approved" if approved else "rejected"
        ),
        "execution_history": [
            f"Human approval: {approved}"
        ]
    }


def report_node(state: IncidentState) -> dict:

    report = {
        "incident_id": state["incident_id"],
        "service": state["service"],
        "description": state["description"],
        "analysis": state.get("root_cause", {}),
        "review": state.get("review", {}),
        "findings": state.get("findings", []),
        "remediation": state.get(
            "remediation_result",
            {"status": "not_executed"}
        ),
        "human_approved": state.get("approved", False),
        "investigation_iterations": state.get("iteration", 0),
        "total_tool_calls": state.get("tool_calls", 0),
        "execution_history": state.get(
            "execution_history", []
        )
    }

    return {
        "final_report": report,
        "status": "completed"
    }


def build_workflow(checkpointer):

    graph = StateGraph(IncidentState)

    graph.add_node("supervisor", supervisor_agent)
    graph.add_node("logs", log_agent)
    graph.add_node("metrics", metrics_agent)
    graph.add_node("knowledge", knowledge_agent)
    graph.add_node("root_cause", root_cause_agent)
    graph.add_node("critic", critic_agent)
    graph.add_node("approval", approval_node)
    graph.add_node("remediation", remediation_agent)
    graph.add_node("report", report_node)

    graph.add_edge(START, "supervisor")

    task_routes = {
        "logs": "logs",
        "metrics": "metrics",
        "knowledge": "knowledge",
        "root_cause": "root_cause"
    }

    for node in [
        "supervisor", "logs", "metrics", "knowledge"
    ]:
        graph.add_conditional_edges(
            node,
            route_task,
            task_routes
        )

    graph.add_edge("root_cause", "critic")

    graph.add_conditional_edges(
        "critic",
        route_review,
        {
            "supervisor": "supervisor",
            "approval": "approval",
            "report": "report"
        }
    )

    graph.add_conditional_edges(
        "approval",
        route_approval,
        {
            "remediation": "remediation",
            "report": "report"
        }
    )

    graph.add_edge("remediation", "report")
    graph.add_edge("report", END)

    return graph.compile(checkpointer=checkpointer)