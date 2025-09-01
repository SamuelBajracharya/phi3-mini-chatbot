from app.models import ChatroomBase
from app.schemas import ChatroomAddSchema
from sqlalchemy.orm import Session

def create_chatroom(chatroom_data: ChatroomAddSchema, user_id: int, db: Session):
    new_chatroom = ChatroomBase(chatroom_name = chatroom_data.chatroom_name, user_id = user_id)
    db.add(new_chatroom)
    db.commit()
    db.refresh(new_chatroom)
    return new_chatroom

def view_chatroom(id: int, db: Session):
    return db.query(ChatroomBase).filter(ChatroomBase.chatroom_id == id).first()

