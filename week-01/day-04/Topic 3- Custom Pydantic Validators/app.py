from pydantic import BaseModel, field_validator, model_validator

class AIQuestionRequest(BaseModel):

    question: str

    # Validates the question field

    @field_validator("question")   
    
    # Defines the validator as a class method
    @classmethod
    def clean_question(cls, value):

# cls -> Refers to the model class   value->The incoming field value
        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty")
            # Rejects invalid data
        return value
    # Important: Always return the value from a successful validator.
    
    
    
    model: str

    @field_validator("model")
    @classmethod
    def validate_model(cls, value):

        value = value.lower().strip()

        allowed_models = ["gemini", "openai", "ollama"]

        if value not in allowed_models:
            raise ValueError("Unsupported AI model")

        return value
    
    
    mode: str
    temperature: float

    @model_validator(mode="after")
    def validate_settings(self):

        if self.mode == "standard" and self.temperature > 0.7:
            raise ValueError(
                "Standard mode temperature must be <= 0.7"
            )

        if self.mode == "creative" and self.temperature <= 0.7:
            raise ValueError(
                "Creative mode temperature must be > 0.7"
            )

        return self

request = AIQuestionRequest(
    question="   Explain RAG   ",
    model="openai",
    mode="creative",
    temperature="0.9"
    
)
print(request)
print(request.question)
print(request.model)