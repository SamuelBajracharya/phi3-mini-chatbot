from app.models import MessageBase
from app.schemas import MessageResponseModel, MessageAddModel
from sqlalchemy.orm import Session

def view_messages(chatroom_id: int, db: Session):
    return db.query(MessageBase).filter(MessageBase.chatroom_id == chatroom_id).all()

def add_message(message_data: MessageAddModel):
    new_message = MessageBase(**message_data.dict())
    db.add(message_data)
    db.commit()
    db.refresh(message_data)
    return message_data