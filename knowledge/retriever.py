import json
from pathlib import Path
from functools import lru_cache

from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore

from core.config import settings


RUNBOOK_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "runbooks.json"
)


@lru_cache(maxsize=1)
def get_vector_store():

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=settings.openai_api_key
    )

    vector_store = InMemoryVectorStore(embeddings)

    with RUNBOOK_PATH.open() as file:
        runbooks = json.load(file)

    documents = [
        Document(
            page_content=runbook["content"],
            metadata={
                "id": runbook["id"],
                "title": runbook["title"]
            }
        )
        for runbook in runbooks
    ]

    vector_store.add_documents(documents)

    return vector_store


def retrieve_runbooks(query: str, k: int = 2) -> list[dict]:

    documents = get_vector_store().similarity_search(
        query,
        k=k
    )

    return [
        {
            "id": doc.metadata["id"],
            "title": doc.metadata["title"],
            "content": doc.page_content
        }
        for doc in documents
    ]