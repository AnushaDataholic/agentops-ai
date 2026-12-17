from core.config import settings
from core.state import IncidentState


TASK_COSTS = {
    "logs": 1,
    "metrics": 2,
    "knowledge": 1
}


def route_task(state: IncidentState) -> str:

    tasks = state.get("pending_tasks", [])

    if not tasks:
        return "root_cause"

    next_task = tasks[0]

    remaining_budget = (
        settings.max_tool_calls
        - state.get("tool_calls", 0)
    )

    if TASK_COSTS[next_task] > remaining_budget:
        return "root_cause"

    return next_task


def route_review(state: IncidentState) -> str:

    analysis = state["root_cause"]
    review = state["review"]

    if review["approved"]:

        if analysis["confidence"] < 0.7:
            return "report"

        if analysis["recommended_action"] == "no_action":
            return "report"

        if state.get("tool_calls", 0) >= settings.max_tool_calls:
            return "report"

        return "approval"

    if state.get("iteration", 0) >= settings.max_agent_iterations:
        return "report"

    if state.get("tool_calls", 0) >= settings.max_tool_calls:
        return "report"

    return "supervisor"


def route_approval(state: IncidentState) -> str:

    if state.get("approved", False):
        return "remediation"

    return "report"