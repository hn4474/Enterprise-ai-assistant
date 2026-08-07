from sqlalchemy import create_engine, Column, String, Text, DateTime, Integer
from sqlalchemy.orm import declarative_base, sessionmaker
from typing import List
from datetime import datetime

from app.repositories.base import ChatRepository
from app.models.schemas import Message

Base = declarative_base()


class MessageRow(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String, index=True, nullable=False)
    role = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)


class SQLiteChatRepository(ChatRepository):
    def __init__(self, db_path: str = "chat_history.db"):
        self.engine = create_engine(f"sqlite:///{db_path}")
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def load_messages(self, session_id: str) -> List[Message]:
        db = self.Session()
        try:
            rows = (
                db.query(MessageRow)
                .filter(MessageRow.session_id == session_id)
                .order_by(MessageRow.id.asc())
                .all()
            )
            return [
                Message(role=r.role, content=r.content, timestamp=r.timestamp)
                for r in rows
            ]
        finally:
            db.close()

    def save_message(self, session_id: str, message: Message) -> None:
        db = self.Session()
        try:
            row = MessageRow(
                session_id=session_id,
                role=message.role,
                content=message.content,
                timestamp=message.timestamp,
            )
            db.add(row)
            db.commit()
        finally:
            db.close()

    def clear_session(self, session_id: str) -> None:
        db = self.Session()
        try:
            db.query(MessageRow).filter(MessageRow.session_id == session_id).delete()
            db.commit()
        finally:
            db.close()
