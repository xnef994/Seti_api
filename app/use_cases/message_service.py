from typing import List
from datetime import datetime
from app.entities.message_entity import MessageEntity
from app.repositories.interface import IMessageRepository
from app.utils.utils import process_message

class MessageService:
    def __init__(self, repo: IMessageRepository):
        self.repo = repo

    def create_message(self, session_id: str, content: str, sender: str) -> MessageEntity:
        clean_content, metadata = process_message(content)
        message_entity = MessageEntity(
            message_id=None,
            session_id=session_id,
            content=clean_content,
            timestamp=datetime.utcnow(),
            sender=sender,
            length_word=metadata["length_word"],
            word_count=metadata["word_count"]
        )
        return self.repo.save(message_entity)

    def list_messages(self) -> List[MessageEntity]:
        return self.repo.get_all()

    def list_messages_by_session(
        self,
        session_id: str,
        sender: str | None = None,
        limit: int = 10,
        offset: int = 0
    ) -> List[MessageEntity]:
        return self.repo.get_by_session(session_id, sender, limit, offset)