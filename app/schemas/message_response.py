from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class Metadata(BaseModel):
    word_count: int
    character_count: int
    processed_at: datetime

class MessageData(BaseModel):
    message_id: Optional[str]
    session_id: str
    content: str
    timestamp: datetime
    sender: str
    metadata: Metadata

class MessageResponse(BaseModel):
    status: str
    data: MessageData
