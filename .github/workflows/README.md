
# AgentOps AI

An intelligent multi-agent incident investigation and
remediation platform designed to assist application
reliability and operations teams.

## Overview

AgentOps AI investigates simulated application failures
by correlating application logs, infrastructure metrics,
deployment history and operational runbooks.

The platform uses stateful agent orchestration, dynamic
task planning, evidence-based root cause analysis,
reflection and human-approved sandbox remediation.

## Architecture

```mermaid
flowchart TD
    A[Incident Request] --> B[Supervisor]
    B --> C[Dynamic Task Routing]
    C --> D[Log Agent]
    C --> E[Metrics Agent]
    C --> F[Knowledge Agent]
    D --> G[Root Cause Analysis]
    E --> G
    F --> G
    G --> H[Critic Agent]
    H -->|More evidence required| B
    H -->|Analysis accepted| I[Human Approval]
    I -->|Approved| J[Sandbox Remediation]
    I -->|Rejected| K[Incident Report]
    J --> K
```

## Key Capabilities

- Stateful multi-agent orchestration with LangGraph
- Dynamic task planning and conditional routing
- Structured LLM outputs using Pydantic
- Retrieval-augmented generation over runbooks
- Independent MCP tool discovery demonstration
- Reflection and bounded investigation loops
- SQLite checkpointing and workflow resumption
- Human-in-the-loop approval
- Deterministic remediation permission policies
- Optional LangSmith execution tracing
- REST APIs with FastAPI
- Automated tests and evaluation dataset
- GitHub Actions continuous integration

## Technology Stack

Python, LangGraph, LangChain, OpenAI, MCP,
FastAPI, Pydantic, SQLite, LangSmith and Pytest.

## Local Setup

Create and activate a Python virtual environment.

Install dependencies:

    pip install -r requirements.txt

Copy .env.example to .env and configure your API key.

## Run the CLI

    python main.py

## Run the API

    python -m uvicorn api.app:app --reload

Swagger documentation:

    http://127.0.0.1:8000/docs

## Run the MCP Demonstration

    python -m integrations.mcp.client

## Run Tests

    python -m pytest tests/ -v

## Run Agent Evaluations

    python -m evaluations.evaluate

## Security and Limitations

All incidents use synthetic data.

Remediation actions are simulated and do not modify
real infrastructure.

The local API is intended for demonstration and does
not currently provide authentication or authorization.

Evaluation results are based on a small synthetic
dataset and are not production reliability guarantees.

The MCP demonstration is separate from the primary
LangGraph investigation workflow.
