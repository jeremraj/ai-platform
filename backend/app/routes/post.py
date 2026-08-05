from fastapi import APIRouter, Depends, HTTPException
from app.models.post import PostRequest
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.db_models import PostDB

router = APIRouter(prefix="/api/v1", tags=["posts"])

@router.get("/", response_model=list[PostRequest])
def read_root(db: Session = Depends(get_db)) -> list[PostRequest]:
    post_list = db.query(PostDB).all()
    return post_list

@router.get("/{number}", response_model=PostRequest)
def get_item(number: int,db: Session = Depends(get_db)) -> PostRequest:
    post = db.query(PostDB).filter(PostDB.id == number).first()
    if post is None:
       raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.post("/posts")
def create_post(post: PostRequest, db: Session = Depends(get_db)):
    data_dict = post.model_dump()
    db_post = PostDB(**data_dict)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)

    return db_post