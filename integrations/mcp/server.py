from mcp.server.fastmcp import FastMCP

from tools.telemetry import (
    get_application_logs,
    get_system_metrics,
    get_deployment_history
)


mcp = FastMCP("AgentOps Telemetry")


@mcp.tool()
def application_logs(service: str) -> list[str]:
    """Retrieve application logs for a service."""

    return get_application_logs.invoke({
        "service": service
    })


@mcp.tool()
def system_metrics(service: str) -> dict:
    """Retrieve infrastructure metrics for a service."""

    return get_system_metrics.invoke({
        "service": service
    })


@mcp.tool()
def deployment_history(service: str) -> dict:
    """Retrieve deployment history for a service."""

    return get_deployment_history.invoke({
        "service": service
    })


if __name__ == "__main__":
    mcp.run(transport="stdio")