from pydantic import BaseModel, Field

class AIQuestionRequest(BaseModel):

    question: str = Field(
        min_length=5,
        max_length=1000
    )

    model: str = Field(
        default="gemini"
    )

    subject: str | None = None

    max_tokens: int = Field(
        default=1000,
        ge=100,
        le=4000
    )

    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0
    )
    
request = AIQuestionRequest(
    question="Explain Retrieval Augmented Generation",
    subject="Generative AI",
    max_tokens=1500,
    temperature=0.5
)

print(request)