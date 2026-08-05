from sqlalchemy import Column, Integer, String
from app.core.database import Base

class PostDB(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable = False)
    content = Column(String, nullable=False)