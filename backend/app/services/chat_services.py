from fastapi import HTTPException
from google import genai
from google.genai import types, errors
from app.core.prompt_loader import render_prompt
from app.core.config import LLM_API_KEY
from app.models.chat import ChatRequest

import json

def get_structured_summary(text: str) -> dict | None:
    prompt = render_prompt("structured_summary.jinja", text=text)
    response = client.models.generate_content(model="gemini-3.5-flash", contents=prompt)
    raw = response.text.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1].removeprefix("json").strip()
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return None

client = genai.Client(api_key=LLM_API_KEY)

'''
We no longer use the history, only for learning purpose this code is still in our app.

few_shot_examples = [
    {"role": "user", "parts": [{"text": "Explain recursion."}]},
    {"role": "model", "parts": [{"text": (
        "Summary: A function that calls itself to solve smaller versions of the same problem.\n"
        "- Needs a base case to stop\n"
        "- Each call should work on a smaller input\n"
        "- Common uses: tree traversal, factorial, fibonacci"
    )}]},
    {"role": "user", "parts": [{"text": "Explain what an API is."}]},
    {"role": "model", "parts": [{"text": (
        "Summary: A defined way for two pieces of software to talk to each other.\n"
        "- Specifies what requests look like and what responses come back\n"
        "- Hides internal implementation details from the caller\n"
        "- Common uses: web services, libraries, OS system calls"
    )}]},
]'''

def get_chatreply(request: ChatRequest):
    chat_session = client.chats.create(model="gemini-3.5-flash",
        config=types.GenerateContentConfig(
        system_instruction=(render_prompt("system_instruction.jinja")), temperature=1.2, max_output_tokens=1000
    ))
    reply_text = ""
    for msg in request.messages:
        if msg.role == "user":
            try:
                response = chat_session.send_message(msg.text)
                reply_text = response.text
            except errors.ClientError as e:
                if e.code == 429:
                    raise HTTPException(status_code=503, detail="AI service is busy right now, please try again shortly.")
                else:
                    raise HTTPException(status_code=502, detail=f"AI service rejected the request: {e.message}")
            except errors.APIError as e:
                raise HTTPException(status_code=502, detail=f"AI service error: {e.message}")
            except Exception as e:
                raise HTTPException(status_code=500, detail="Unexpected error while contacting the AI service.")
        return reply_text

# if __name__ == "__main__":
#     result = get_structured_summary(
#         "Lions live in social groups called prides, with lionesses doing most of the hunting."
#     )
#     print(result)