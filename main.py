from fastapi import FastAPI, HTTPException, Depends
from typing import Annotated
from sqlalchemy.orm import Session
from app.database import get_db, engine, Base

app = FastAPI()

Base.metadata.create_all(bind=engine)