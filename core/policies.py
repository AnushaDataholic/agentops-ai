ALLOWED_ACTIONS = {
    "order-service": {
        "reset_connection_pool",
        "restart_service"
    },
    "cart-service": {
        "restart_service"
    },
    "payment-service": {
        "rollback_deployment"
    }
}


def validate_remediation(
    service: str,
    action: str,
    approved: bool
) -> None:

    if not approved:
        raise PermissionError(
            "Human approval is required"
        )

    if action not in ALLOWED_ACTIONS.get(service, set()):
        raise PermissionError(
            f"Action {action} is not permitted for {service}"
        )