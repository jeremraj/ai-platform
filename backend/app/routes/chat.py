from fastapi import APIRouter

from backend.app.models.chat import ChatRequest
from backend.app.services.chat_services import get_chatreply


router = APIRouter(prefix="/api/v1", tags=["chat"])
@router.post("/chat")
def chat(request: ChatRequest):
    reply = get_chatreply(request)
    return {"reply": reply}