import pytest

from tools.remediation import execute_remediation


def test_approved_remediation():

    result = execute_remediation(
        "order-service",
        "reset_connection_pool",
        True
    )

    assert result["status"] == "simulated_success"
    assert result["sandbox"] is True


def test_missing_approval():

    with pytest.raises(PermissionError):

        execute_remediation(
            "order-service",
            "reset_connection_pool",
            False
        )


def test_unauthorized_action():

    with pytest.raises(PermissionError):

        execute_remediation(
            "cart-service",
            "rollback_deployment",
            True
        )