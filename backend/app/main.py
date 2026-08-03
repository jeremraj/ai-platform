from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel
from backend.app.config import LLM_API_KEY
from google import genai

app = FastAPI()
post_list = []
client = genai.Client(api_key=LLM_API_KEY)

class PostRequest(BaseModel):
    title: str
    content: str

class ChatRequest(BaseModel):
    text: str

@app.get("/api/v1/")
def read_root() -> dict:
    return {"message": post_list}

@app.get("/api/v1/{number}")
def get_item(number: int) -> dict:
    return {"message": post_list[number]}

@app.post("/api/v1/echo")
def create_post(post: PostRequest) -> dict:
    post_list.append({"title": post.title.upper(),"content": post.content.upper()})
    return{"message":f"post created: {post.title}"}

@app.post("/api/v1/chat")
def chat(message: ChatRequest):
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=message.text
    )
    reply = response.text
    return{"reply":reply}