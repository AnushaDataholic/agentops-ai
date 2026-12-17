from langchain_core.tools import tool
from knowledge.retriever import retrieve_runbooks


@tool
def search_runbooks(query: str) -> list[dict]:
    """Search operational runbooks for relevant solutions."""
    return retrieve_runbooks(query)