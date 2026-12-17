from core.policies import validate_remediation


def execute_remediation(
    service: str,
    action: str,
    approved: bool
) -> dict:

    validate_remediation(
        service=service,
        action=action,
        approved=approved
    )

    return {
        "service": service,
        "action": action,
        "status": "simulated_success",
        "sandbox": True,
        "verified": False,
        "message": (
            f"Simulated {action} for {service}. "
            "No production infrastructure was modified."
        )
    }