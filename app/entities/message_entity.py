from dataclasses import dataclass
from datetime import datetime

@dataclass
class MessageEntity:
    message_id: str | None
    session_id: str
    content: str
    timestamp: datetime
    sender: str
    length_word: int
    word_count: int