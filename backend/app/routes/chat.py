from fastapi import APIRouter, Depends, HTTPException

from app.models.chat import ChatMessage,ChatRequest
from app.services.chat_services import get_chatreply
from app.repositories.chat_repository import ChatRepository, get_chat_repository


router = APIRouter(prefix="/api/v1/chat", tags=["chat"])
@router.post("/")
def chat(request: ChatRequest, repo: ChatRepository = Depends(get_chat_repository)):
    latest_user_message = request.messages[-1]  # the one just typed, assuming frontend appends before sending
    repo.create({"role": latest_user_message.role, "text": latest_user_message.text})

    reply = get_chatreply(request)

    repo.create({"role": "assistant", "text": reply})
    return {"reply": reply}

@router.get("/history")
def get_history(repo: ChatRepository = Depends(get_chat_repository)) -> list[ChatMessage]:
    #rows = repo.get_all()
    return repo.get_all()

@router.get("/{chat_id}")
def get_by_id(chat_id: int,repo: ChatRepository = Depends(get_chat_repository)) -> ChatMessage | None:
    chat = repo.get_by_id(chat_id)
    if chat is None:
        raise HTTPException(status_code=404, detail="Chat not found")
    return chat

@router.delete("/{chat_id}")
def delete_chat(chat_id: int, repo: ChatRepository = Depends(get_chat_repository)):
    chat = repo.delete(chat_id)
    if chat is None:
        raise HTTPException(status_code=404, detail="Chat not found")
    return chat


