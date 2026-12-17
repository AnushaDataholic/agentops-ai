from core.state import IncidentState
from tools.remediation import execute_remediation


def remediation_agent(state: IncidentState) -> dict:

    action = state["root_cause"]["recommended_action"]

    try:
        result = execute_remediation(
            service=state["service"],
            action=action,
            approved=state.get("approved", False)
        )

        status = "remediation_simulated"

    except PermissionError as error:

        result = {
            "status": "blocked",
            "message": str(error)
        }

        status = "remediation_blocked"

    return {
        "remediation_result": result,
        "status": status,
        "tool_calls": state.get("tool_calls", 0) + 1,
        "execution_history": [
            f"Remediation status: {status}"
        ]
    }