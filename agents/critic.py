import json

from core.llm import get_llm
from core.state import IncidentState
from core.schemas import ReviewResult


def critic_agent(state: IncidentState) -> dict:

    llm = get_llm().with_structured_output(ReviewResult)

    review = llm.invoke([
        (
            "system",
            """
            You are an independent incident analysis reviewer.

            Evaluate whether the proposed root cause is
            supported by the supplied evidence.

            Reject unsupported conclusions, contradictions,
            invented evidence and unsafe recommendations.

            Identify missing evidence when rejecting.
            Approval means the analysis is sufficiently
            supported, not authorization to execute actions.
            """
        ),
        (
            "human",
            json.dumps({
                "findings": state.get("findings", []),
                "analysis": state["root_cause"]
            })
        )
    ])

    return {
        "review": review.model_dump(),
        "execution_history": [
            f"Critic review approved: {review.approved}"
        ]
    }