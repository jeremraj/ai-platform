from fastapi import Depends
from sqlalchemy.orm import Session
from app.models.db_models import PostDB
from app.core.database import get_db

class PostRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[PostDB]:
        return self.db.query(PostDB).all()

    def get_by_id(self, post_id: int) -> PostDB | None:
        return self.db.query(PostDB).filter(PostDB.id == post_id).first()

    def create(self, post_data: dict) -> PostDB:
        db_post = PostDB(**post_data)
        self.db.add(db_post)
        self.db.commit()
        self.db.refresh(db_post)
        return db_post

    def update(self, post_id: int, post_data: dict) -> PostDB | None:
        post = self.db.query(PostDB).filter(PostDB.id == post_id).first()
        if post is None:
            return None
        for key, value in post_data.items():
            setattr(post, key, value)
        self.db.commit()
        self.db.refresh(post)
        return post

    def delete(self, post_id: int) -> PostDB | None:
        post = self.db.query(PostDB).filter(PostDB.id == post_id).first()
        if post is None:
            return None
        self.db.delete(post)
        self.db.commit()
        return post

#Indipendednt function not related to the PsotRepository class
def get_post_repository(db: Session = Depends(get_db)) -> PostRepository:
        return PostRepository(db)
        