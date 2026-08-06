from typing import List
from app.models.schemas import Message
from app.core.config import settings


def trim_history(messages: List[Message]) -> List[Message]:
    """
    Keep the system message (if any) plus the most recent N turns.
    Prevents unbounded context growth — the bottleneck flagged in the original review.
    """
    system_msgs = [m for m in messages if m.role == "system"]
    other_msgs = [m for m in messages if m.role != "system"]

    trimmed = other_msgs[-settings.max_history_messages:]
    return system_msgs + trimmed