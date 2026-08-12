from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String
from app.core.database import Base

class PostDB(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable = False)
    content = Column(String, nullable=False)

class ChatDB(Base):
    __tablename__ = "chat_messages"
    id = Column(Integer, primary_key=True)
    role = Column(String(50))      # "user" or "assistant"
    text = Column(String)       # message text
    created_at = Column(DateTime, default=datetime.utcnow)