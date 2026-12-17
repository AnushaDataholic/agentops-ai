from core.config import settings

from workflows.routing import (
    route_task,
    route_review,
    route_approval
)


def test_dynamic_routing():

    state = {
        "pending_tasks": ["metrics", "logs"],
        "tool_calls": 0
    }

    assert route_task(state) == "metrics"


def test_tool_budget():

    state = {
        "pending_tasks": ["logs"],
        "tool_calls": settings.max_tool_calls
    }

    assert route_task(state) == "root_cause"


def test_reflection_limit():

    state = {
        "root_cause": {},
        "review": {"approved": False},
        "iteration": settings.max_agent_iterations,
        "tool_calls": 1
    }

    assert route_review(state) == "report"


def test_human_rejection():

    assert route_approval({
        "approved": False
    }) == "report"


def test_human_approval():

    assert route_approval({
        "approved": True
    }) == "remediation"