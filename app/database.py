from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base


_DATABASE_URL = "postgresql://postgres:samuel@localhost:5432/chatbot"

engine = create_engine(_DATABASE_URL)

local_session = sessionmaker(autoflush=False, autoCommit=False, bind=engine)

Base = declarative_base()

def get_db():
    db = local_session()
    try:
        yield db
    finally:
        db.close()
    

