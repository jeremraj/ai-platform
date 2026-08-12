from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ChatMessage(BaseModel):
    role: str
    text: str
    created_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class ChatRequest(BaseModel):
    messages: list[ChatMessage]