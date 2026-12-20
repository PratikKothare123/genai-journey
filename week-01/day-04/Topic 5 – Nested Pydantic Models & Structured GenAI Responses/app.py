from pydantic import BaseModel, Field
#Remember: Pydantic validates the entire structure, not just the top-level fields.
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
    
data = {
    "answer": "RAG retrieves relevant documents before generating an answer.",
    "sources": [
        {
            "filename": "RAG_Notes.pdf",
            "page": 6
        },
        {
            "filename": "AI_Notes.pdf",
            "page": 12
        }
    ],
    "metadata": {
        "model": "gemini",
        "tokens_used": 150
    }
}

response = AIResponse.model_validate(data)


print(response.answer)

print(response.sources[0].filename)
print(response.sources[0].page)

print(response.metadata.model)
print(response.metadata.tokens_used)
# print(response.answer);
