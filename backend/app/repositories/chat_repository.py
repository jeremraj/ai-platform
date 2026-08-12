from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.db_models import ChatDB


class ChatRepository:
    def __init__(self,db:Session):
        self.db = db

    def get_all(self) -> list[ChatDB]:
         return self.db.query(ChatDB).all()

    def get_by_id(self, message_id: int) -> ChatDB | None:
         return self.db.query(ChatDB).filter(ChatDB.id == message_id).first()

    def create(self, message_data: dict) -> ChatDB:
         db_chat = ChatDB(**message_data)
         self.db.add(db_chat)
         self.db.commit()
         self.db.refresh(db_chat)
         return db_chat

    def delete(self, message_id: int) -> ChatDB|None:
         chat = self.db.query(ChatDB).filter(ChatDB.id == message_id).first()
         if chat is None:
              return None
         self.db.delete(chat)
         self.db.commit()
         return chat


#Indipendednt function not related to the PsotRepository class
def get_chat_repository(db: Session = Depends(get_db)) -> ChatRepository:
        return ChatRepository(db)