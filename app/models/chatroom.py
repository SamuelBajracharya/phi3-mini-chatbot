from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base

class ChatroomBase(Base):
    __tablename__ = "chatroom_metadata"

    chatroom_id = Column(Integer, primary_key=True, index=True)
    chatroom_name = Column(String, index=True, nullable=False)
    user_id = Column(ForeignKey("users.user_id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    