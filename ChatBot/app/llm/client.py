from langchain_openai import ChatOpenAI
from app.core.config import settings


def get_llm_client() -> ChatOpenAI:
    return ChatOpenAI(
        model_name=settings.model_name,
        temperature=settings.model_temperature,
        api_key=settings.openai_api_key,
        timeout=30,
        max_retries=2,
    )