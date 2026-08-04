from google import genai

from backend.app.core.config import LLM_API_KEY
from backend.app.models.chat import ChatRequest


client = genai.Client(api_key=LLM_API_KEY)

def get_chatreply(request: ChatRequest):
    chat_session = client.chats.create(model="gemini-3.5-flash")
    reply_text = ""
    for msg in request.messages:
        if msg.role == "user":
            response = chat_session.send_message(msg.text)
            reply_text = response.text
    return reply_text