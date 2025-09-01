from pydantic import BaseModel
from datetime import datetime
from app.models import RoleEnum


class MessageResponseModel(BaseModel):
    message_id: int
    message: str
    role: RoleEnum
    chatroom_id: int
    created_at: datetime

class MessageAddModel(BaseModel):
    message: str
    role: RoleEnum
    chatroom_id:int
