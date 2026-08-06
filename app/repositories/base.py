from abc import ABC, abstractmethod
from typing import List
from app.models.schemas import Message


class ChatRepository(ABC):
    @abstractmethod
    def load_messages(self, session_id: str) -> List[Message]:
        ...

    @abstractmethod
    def save_message(self, session_id: str, message: Message) -> None:
        ...

    @abstractmethod
    def clear_session(self, session_id: str) -> None:
        ...