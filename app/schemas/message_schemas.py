from pydantic import BaseModel, Field, constr
from datetime import datetime
import uuid

class MessageBase(BaseModel):
    session_id: str = Field(..., description="Identificador de sesión (UUID o string)")
    content: constr(min_length=1, max_length=500) = Field(..., description="Contenido del mensaje")  # type: ignore
    sender: str = Field(..., pattern="^(user|system)$", description="Quién envió el mensaje: 'user' o 'system'")

class MessageCreate(MessageBase):
    pass

class Message(MessageBase):
    message_id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="Identificador único del mensaje")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Marca de tiempo en formato ISO")
    length_word: int
    word_count: int

    class Config:
        orm_mode = True