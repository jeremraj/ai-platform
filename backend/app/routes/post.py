from fastapi import APIRouter, Depends, HTTPException
from app.models.post import PostRequest
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.db_models import PostDB
from app.repositories.post_repository import PostRepository

router = APIRouter(prefix="/api/v1", tags=["posts"])

@router.get("/", response_model=list[PostRequest])
def read_root(db: Session = Depends(get_db)) -> list[PostRequest]:
    repo = PostRepository(db)
    return repo.get_all()

@router.get("/{number}", response_model=PostRequest)
def get_item(number: int,db: Session = Depends(get_db)) -> PostRequest:
    repo = PostRepository(db)
    post = repo.get_by_id(number)
    if post is None:
       raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.post("/posts")
def create_post(post: PostRequest, db: Session = Depends(get_db)):
    repo = PostRepository(db)
    data_dict = post.model_dump()
    return repo.create(data_dict)

@router.put("/posts/{id}")
def update_post(id: int,update: PostRequest ,db: Session = Depends(get_db)):
    repo = PostRepository(db)
    data_dict = update.model_dump()
    post = repo.update(id, data_dict)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.delete("/posts/{id}")
def delete_post(id: int, db:Session = Depends(get_db)):
    repo = PostRepository(db)
    post = repo.delete(id)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post