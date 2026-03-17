from pydantic import BaseModel

class UploadFile(BaseModel):
    file_path: str

class ChatRequest(BaseModel):
    question_asked: str