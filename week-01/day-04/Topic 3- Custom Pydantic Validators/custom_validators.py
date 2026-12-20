from pydantic import BaseModel, Field, field_validator, model_validator

class AIQuestionRequest(BaseModel):

    question: str = Field(
        min_length=5,
        max_length=1000
    )

    model: str = "gemini"

    mode: str = "standard"

    temperature: float = Field(
        default=0.5,
        ge=0.0,
        le=2.0
    )

    max_tokens: int = Field(
        default=1000,
        ge=100,
        le=4000
    )

    @field_validator("question")
    @classmethod
    def clean_question(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty")

        return value

    @field_validator("model")
    @classmethod
    def validate_model(cls, value):

        value = value.lower().strip()

        if value not in ["gemini", "openai", "ollama"]:
            raise ValueError("Unsupported model")

        return value

    @model_validator(mode="after")
    def validate_mode(self):

        if self.mode == "standard" and self.temperature > 0.7:
            raise ValueError("Standard mode requires temperature <= 0.7")

        if self.mode == "creative" and self.temperature <= 0.7:
            raise ValueError("Creative mode requires temperature > 0.7")

        return self
    
request = AIQuestionRequest(
    question="   Explain RAG   ",
    model="GEMINI",
    mode="standard",
    temperature=0.5
)

print(request)