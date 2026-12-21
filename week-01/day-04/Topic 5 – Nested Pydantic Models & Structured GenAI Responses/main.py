from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Source(BaseModel):
    filename: str
    page: int = Field(gt=0)


class ResponseMetadata(BaseModel):
    model: str
    tokens_used: int = Field(ge=0)


class AIResponse(BaseModel):
    answer: str
    sources: list[Source] = Field(default_factory=list)
    metadata: ResponseMetadata
    confidence: float = Field(ge=0, le=1)


@app.get("/ai/answer", response_model=AIResponse)
async def get_answer():

    return {
        "answer": "Normalization organizes database tables to reduce redundancy.",
        "sources": [
            {
                "filename": "DBMS_Notes.pdf",
                "page": 10
            }
        ],
        "metadata": {
            "model": "gemini",
            "tokens_used": 120
        },
        "confidence": 0.95
    }