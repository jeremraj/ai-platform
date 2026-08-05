from fastapi import FastAPI
from app.core.database import Base, engine
from app.models import db_models

from app.routes import chat, post

app = FastAPI()

app.include_router(post.router)
app.include_router(chat.router)

Base.metadata.create_all(bind=engine)