from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.use_cases.message_service import MessageService
from app.repositories.message_repository import MessageRepository
from app.schemas.message_schemas import MessageCreate
from app.schemas.message_response import MessageResponse, MessageData, Metadata

app = FastAPI(title="API de Mensajes con Clean Architecture")

def get_message_service(db: Session = Depends(get_db)) -> MessageService:
    repo = MessageRepository(db)
    return MessageService(repo)

def build_message_response(message_entity):
    """
    Construye un objeto MessageResponse a partir de MessageEntity
    """
    metadata = Metadata(
        word_count=message_entity.word_count,
        character_count=message_entity.length_word,  # puedes cambiar a len(message_entity.content)
        processed_at=datetime.utcnow()
    )
    message_data = MessageData(
        message_id=message_entity.message_id,
        session_id=message_entity.session_id,
        content=message_entity.content,
        timestamp=message_entity.timestamp,
        sender=message_entity.sender,
        metadata=metadata
    )
    return MessageResponse(status="success", data=message_data)

@app.post("/messages/", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
def create_message(message: MessageCreate, service: MessageService = Depends(get_message_service)):
    try:
        saved_message = service.create_message(message.session_id, message.content, message.sender)
        return build_message_response(saved_message)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/messages/", response_model=list[MessageResponse], status_code=status.HTTP_200_OK)
def list_messages(service: MessageService = Depends(get_message_service)):
    messages = service.list_messages()
    if not messages:
        raise HTTPException(status_code=404, detail="No hay mensajes registrados.")
    return [build_message_response(m) for m in messages]
