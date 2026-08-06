from typing import List, Generator
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from app.models.schemas import Message
from app.llm.client import get_llm_client
from app.services.memory_service import trim_history
from app.core.security import sanitize_input

_llm = get_llm_client()


def _to_langchain_messages(messages: List[Message]):
    converted = []
    for m in messages:
        if m.role == "system":
            converted.append(SystemMessage(content=m.content))
        elif m.role == "human":
            converted.append(HumanMessage(content=m.content))
        elif m.role == "ai":
            converted.append(AIMessage(content=m.content))
    return converted


def stream_response(history: List[Message], user_input: str) -> Generator[str, None, str]:
    clean_input = sanitize_input(user_input)
    trimmed = trim_history(history)
    lc_messages = _to_langchain_messages(trimmed) + [HumanMessage(content=clean_input)]

    full_text = ""
    try:
        for chunk in _llm.stream(lc_messages):
            piece = chunk.content or ""
            full_text += piece
            yield piece
    except Exception as e:
        error_msg = f"[Error contacting model: {str(e)}]"
        yield error_msg
        full_text = error_msg

    return full_text
