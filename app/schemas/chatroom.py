from pydantic import BaseModel
from datetime import datetime

class ChatroomResponseSchema(BaseModel):
    chatroom_id: int
    chatroom_name: str
    user_id: int
    created_at: datetime

class ChatroomAddSchema(BaseModel):
    chatroom_name: str
    