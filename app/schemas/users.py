from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UserResponseSchema(BaseModel):
    username: str
    email: str
    name: str
    created_at: datetime

class UserAddSchema(BaseModel):
    username: str
    email: str
    name: str
    password: str

class UserUpdateSchema(BaseModel):
    username: Optional[str] = None
    name: Optional[str] = None
    password: Optional[str] = None

