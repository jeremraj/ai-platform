from pydantic import BaseModel, ConfigDict


class PostRequest(BaseModel):
    title: str
    content: str

    model_config = ConfigDict(from_attributes=True)