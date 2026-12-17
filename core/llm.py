from functools import lru_cache
from langchain_openai import ChatOpenAI
from core.config import settings


@lru_cache(maxsize=1)
def get_llm() -> ChatOpenAI:
    return ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
        temperature=0,
        timeout=settings.execution_timeout_seconds,
        max_retries=2
    )