from pydantic import BaseModel, Field, field_validator


class Question(BaseModel):
    id: int
    subject: str
    year: int
    text: str


class AIQuestionRequest(BaseModel):
    question: str = Field(min_length=5, max_length=1000)
    subject: str
    model: str = "gemini"
    max_tokens: int = Field(default=500, ge=100, le=4000)

    @field_validator("question")
    @classmethod
    def clean_question(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Question cannot be empty")
        return value

    @field_validator("subject")
    @classmethod
    def validate_subject(cls, value: str) -> str:
        allowed = {"dbms": "DBMS", "java": "Java", "python": "Python", "os": "OS"}
        key = value.strip().lower()
        if key not in allowed:
            raise ValueError("Subject must be one of: DBMS, Java, Python, OS")
        return allowed[key]

    @field_validator("model")
    @classmethod
    def validate_model(cls, value: str) -> str:
        value = value.strip().lower()
        if value not in ["gemini", "openai"]:
            raise ValueError("Model must be 'gemini' or 'openai'")
        return value


class AIQuestionResponse(BaseModel):
    question: str
    subject: str
    model: str
    answer: str