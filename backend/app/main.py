from fastapi import FastAPI

from backend.app.routes import chat, post

app = FastAPI()

app.include_router(post.router)
app.include_router(chat.router)
