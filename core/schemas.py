from typing import Literal
from pydantic import BaseModel, Field


class InvestigationPlan(BaseModel):
    objective: str

    tasks: list[
        Literal["logs", "metrics", "knowledge"]
    ] = Field(min_length=1, max_length=3)

    reasoning: str


class AgentFinding(BaseModel):
    summary: str
    evidence: list[str]
    recommendations: list[str]


class RootCauseAnalysis(BaseModel):
    root_cause: str
    evidence: list[str]

    confidence: float = Field(ge=0, le=1)

    severity: Literal[
        "low", "medium", "high", "critical"
    ]

    recommended_action: Literal[
        "restart_service",
        "reset_connection_pool",
        "rollback_deployment",
        "no_action"
    ]

    explanation: str


class ReviewResult(BaseModel):
    approved: bool
    feedback: str
    missing_evidence: list[str]


class IncidentRequest(BaseModel):
    service: Literal[
        "order-service",
        "cart-service",
        "payment-service"
    ]

    description: str = Field(
        min_length=5,
        max_length=2000
    )


class ApprovalRequest(BaseModel):
    approved: bool