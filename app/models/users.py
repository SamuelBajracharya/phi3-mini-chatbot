from sqlalchemy import Column, String, Integer, DateTime

from app.database import Base
from database.sql import func

class UsersBase(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String, index=True, nullable=False)
    email = Column(String, index=True, nullable=False)
    name = Column(String, nullable=False)
    hash_password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
