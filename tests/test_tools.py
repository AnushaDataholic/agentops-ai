import pytest

from tools.telemetry import (
    get_application_logs,
    get_system_metrics,
    get_deployment_history
)


def test_application_logs():

    logs = get_application_logs.invoke({
        "service": "order-service"
    })

    assert any("HikariPool" in log for log in logs)


def test_system_metrics():

    metrics = get_system_metrics.invoke({
        "service": "order-service"
    })

    assert metrics["active_db_connections"] == 100


def test_deployment_history():

    deployment = get_deployment_history.invoke({
        "service": "payment-service"
    })

    assert deployment["recent_deployment"] is True


def test_invalid_service():

    with pytest.raises(ValueError):

        get_application_logs.invoke({
            "service": "unknown-service"
        })