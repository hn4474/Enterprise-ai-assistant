from pydantic import BaseModel
from typing import Literal
from datetime import datetime


class Message(BaseModel):
    role: Literal["system", "human", "ai"]
    content: str
    timestamp: datetime = datetime.utcnow()