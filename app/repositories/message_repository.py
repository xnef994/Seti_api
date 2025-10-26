from sqlalchemy.orm import Session
from app.model.message_model import MessageORM
from app.entities.message_entity import MessageEntity
from app.repositories.interface import IMessageRepository

class MessageRepository(IMessageRepository):
    def __init__(self, db: Session):
        self.db = db

    def save(self, entity: MessageEntity) -> MessageEntity:
        message_orm = MessageORM(
            session_id=entity.session_id,
            content=entity.content,
            timestamp=entity.timestamp,
            sender=entity.sender,
            length_word=entity.length_word,
            word_count=entity.word_count
        )
        self.db.add(message_orm)
        self.db.commit()
        self.db.refresh(message_orm)
        entity.message_id = message_orm.message_id
        return entity

    def get_all(self) -> list[MessageEntity]:
        orm_messages = self.db.query(MessageORM).all()
        return [
            MessageEntity(
                message_id=m.message_id,
                session_id=m.session_id,
                content=m.content,
                timestamp=m.timestamp,
                sender=m.sender,
                length_word=m.length_word,
                word_count=m.word_count
            )
            for m in orm_messages
        ]
    
    
    def get_by_session(
        self,
        session_id: str,
        sender: str | None = None,
        limit: int = 10,
        offset: int = 0
    ) -> list[MessageEntity]:
        """
        Obtiene los mensajes filtrados por session_id, con soporte opcional
        para filtrado por sender y paginación (limit/offset).
        """
        query = self.db.query(MessageORM).filter(MessageORM.session_id == session_id)

        # Filtro opcional por remitente
        if sender:
            query = query.filter(MessageORM.sender == sender)

        # Paginación
        orm_messages = query.offset(offset).limit(limit).all()

        return [
            MessageEntity(
                message_id=m.message_id,
                session_id=m.session_id,
                content=m.content,
                timestamp=m.timestamp,
                sender=m.sender,
                length_word=m.length_word,
                word_count=m.word_count
            )
            for m in orm_messages
        ]