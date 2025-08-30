from sqlalchemy import Column, String, Integer, DateTime

from app.database import Base
from database.sql import func

class UsersBase(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String, index=True)
    email = Column(String, index=True)
    name = Column(String)
    hash_password = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
