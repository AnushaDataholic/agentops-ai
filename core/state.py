from typing import TypedDict, Any, Annotated
from operator import add


class IncidentState(TypedDict, total=False):

    incident_id: str
    service: str
    description: str

    plan: dict[str, Any]
    pending_tasks: list[str]

    findings: Annotated[list[dict], add]

    root_cause: dict[str, Any]
    review: dict[str, Any]

    iteration: int
    tool_calls: int

    approved: bool
    remediation_result: dict[str, Any]

    status: str
    final_report: dict[str, Any]

    execution_history: Annotated[list[str], add]