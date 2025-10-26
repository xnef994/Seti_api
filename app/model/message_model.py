from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import datetime
import uuid
from sqlalchemy import String

class Base(DeclarativeBase):
    pass

class MessageORM(Base):
    __tablename__ = "messages"

    message_id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id: Mapped[str] = mapped_column(nullable=False)
    content: Mapped[str] = mapped_column(String(500), nullable=False)
    timestamp: Mapped[datetime] = mapped_column(default=datetime.utcnow, nullable=False)
    sender: Mapped[str] = mapped_column(nullable=False)
    length_word: Mapped[int] = mapped_column(nullable=False)
    word_count: Mapped[int] = mapped_column(nullable=False)
