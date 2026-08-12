from fastapi import APIRouter, Depends, HTTPException
from app.models.post import PostRequest
from app.repositories.post_repository import PostRepository, get_post_repository

router = APIRouter(prefix="/api/v1", tags=["posts"])

@router.get("/", response_model=list[PostRequest])
def read_root(repo: PostRepository = Depends(get_post_repository)) -> list[PostRequest]:
    return repo.get_all()

@router.get("/{number}", response_model=PostRequest)
def get_item(number: int,repo: PostRepository = Depends(get_post_repository)) -> PostRequest:
    post = repo.get_by_id(number)
    if post is None:
       raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.post("/posts")
def create_post(post: PostRequest, repo: PostRepository = Depends(get_post_repository)):
    data_dict = post.model_dump()
    return repo.create(data_dict)

@router.put("/posts/{id}")
def update_post(id: int,update: PostRequest ,repo: PostRepository = Depends(get_post_repository)):
    data_dict = update.model_dump()
    post = repo.update(id, data_dict)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.delete("/posts/{id}")
def delete_post(id: int, repo: PostRepository = Depends(get_post_repository)):
    post = repo.delete(id)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post