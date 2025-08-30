from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base
import enum

class RoleEnum(enum.Enum):
    PROMPT = "prompt"
    RESPONSE = "response"


class MessageBase(Base):
    __tablename__ = "messages"

    message_id = Column(Integer, primary_key=True, index=True)
    message = Column(String)
    role = Column(Enum(RoleEnum))
    user_id = Column(ForeignKey("users.user_id"))
    chatroom_id = Column(ForeignKey("chatroom_metadata.chatroom_id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())