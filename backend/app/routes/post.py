from fastapi import APIRouter
from backend.app.models.post import PostRequest
router = APIRouter(prefix="/api/v1", tags=["posts"])

post_list = []


@router.get("/")
def read_root() -> dict:
    return {"message": post_list}

@router.get("/{number}")
def get_item(number: int) -> dict:
    return {"message": post_list[number]}

@router.post("/echo")
def create_post(post: PostRequest) -> dict:
    post_list.append({"title": post.title.upper(),"content": post.content.upper()})
    return{"message":f"post created: {post.title}"}