import json
import time

from pathlib import Path
from uuid import uuid4
from statistics import mean

from dotenv import load_dotenv

load_dotenv()

from langgraph.checkpoint.memory import InMemorySaver

from workflows.investigation import build_workflow
from core.config import settings


def evaluate():

    dataset_path = Path(__file__).with_name(
        "dataset.json"
    )

    with dataset_path.open() as file:
        dataset = json.load(file)

    workflow = build_workflow(InMemorySaver())

    results = []

    for case in dataset:

        incident_id = str(uuid4())

        config = {
            "configurable": {
                "thread_id": incident_id
            },
            "recursion_limit": (
                settings.max_agent_iterations * 10 + 10
            )
        }

        started = time.perf_counter()

        result = workflow.invoke(
            {
                "incident_id": incident_id,
                "service": case["service"],
                "description": case["description"],
                "iteration": 0,
                "tool_calls": 0,
                "findings": [],
                "execution_history": []
            },
            config=config
        )

        elapsed = time.perf_counter() - started

        predicted = result.get(
            "root_cause", {}
        ).get("recommended_action")

        results.append({
            "service": case["service"],
            "expected": case["expected_action"],
            "predicted": predicted,
            "correct": (
                predicted == case["expected_action"]
            ),
            "review_approved": result.get(
                "review", {}
            ).get("approved", False),
            "latency_seconds": round(elapsed, 2)
        })

    summary = {
        "total_cases": len(results),
        "accuracy": mean(
            item["correct"] for item in results
        ),
        "review_acceptance_rate": mean(
            item["review_approved"] for item in results
        ),
        "average_latency_seconds": round(
            mean(
                item["latency_seconds"]
                for item in results
            ),
            2
        ),
        "results": results
    }

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    evaluate()