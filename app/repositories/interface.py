from abc import ABC, abstractmethod
from typing import List
from app.entities.message_entity import MessageEntity

class IMessageRepository(ABC):

    @abstractmethod
    def save(self, message: MessageEntity) -> MessageEntity:
        pass

    @abstractmethod
    def get_all(self) -> List[MessageEntity]:
        pass


    @abstractmethod
    def get_by_session(
        self,
        session_id: str,
        sender: str | None = None,
        limit: int = 10,
        offset: int = 0
    ) -> List[MessageEntity]:
        pass