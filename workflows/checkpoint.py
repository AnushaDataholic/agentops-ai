import sqlite3

from langgraph.checkpoint.sqlite import SqliteSaver
from workflows.investigation import build_workflow


def create_workflow(
    database_path: str = "agentops.db"
):

    connection = sqlite3.connect(
        database_path,
        check_same_thread=False
    )

    checkpointer = SqliteSaver(connection)

    workflow = build_workflow(checkpointer)

    return workflow, connection