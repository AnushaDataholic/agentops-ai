import json
from pathlib import Path
from langchain_core.tools import tool


DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "incidents.json"
)


def load_incidents() -> dict:
    with DATA_PATH.open() as file:
        return json.load(file)


def get_service_data(service: str) -> dict:
    incidents = load_incidents()

    if service not in incidents:
        raise ValueError(f"Unknown service: {service}")

    return incidents[service]


@tool
def get_application_logs(service: str) -> list[str]:
    """Retrieve application error logs for a service."""
    return get_service_data(service)["logs"]


@tool
def get_system_metrics(service: str) -> dict:
    """Retrieve CPU, memory, database and error metrics."""
    return get_service_data(service)["metrics"]


@tool
def get_deployment_history(service: str) -> dict:
    """Retrieve current and previous deployment information."""
    return get_service_data(service)["deployment"]