from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI()


class AIQuestionRequest(BaseModel):
    question: str = Field(min_length=5)
    model: str = "gemini"
    max_tokens: int = Field(default=1000, ge=100, le=4000)

@app.get("/")
async def home_request():
    return{
        "This is Home Route"
    }

@app.post("/api/ai/ask")
async def ask_ai(request: AIQuestionRequest):
    return {
        "question": request.question,
        "model": request.model,
        "max_tokens": request.max_tokens,
    }
    
