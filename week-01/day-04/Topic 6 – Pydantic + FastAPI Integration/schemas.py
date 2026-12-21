from pydantic import BaseModel, Field, field_validator

#Request Model – Validate incoming data
class AIQuestionRequest(BaseModel):
    question: str = Field(min_length=5, max_length=1000)
    model: str = "gemini"
    max_tokens: int = Field(default=1000, ge=100, le=4000)
    subject :str

    @field_validator("question")
    @classmethod
    def validate_question(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty")

        return value

    @field_validator("model")
    @classmethod
    def validate_model(cls, value):
        value = value.lower()

        if value not in ["gemini", "openai"]:
            raise ValueError("Unsupported model")

        return value
    
    @field_validator("subject")
    @classmethod
    def valid_subject(cls,value:str)->str:
        
        allowed_subjects = {
            "dbms": "DBMS",
            "java": "Java",
            "python": "Python",
        }
        key = value.lower().strip()
        if key not in allowed_subjects:
            raise ValueError("Not a valid subject. Allowed: DBMS, Java, Python.")
        return allowed_subjects[key]


#. Response Model – Structure outgoing data
class Source(BaseModel):
    filename: str
    page: int = Field(gt=0)


class ResponseMetadata(BaseModel):
    model: str
    tokens_used: int = Field(ge=0)


class AIQuestionResponse(BaseModel):
    answer: str
    subject: str
    confidence: float = Field(ge=0.0, le=1.0) # Added: between 0 and 1
    sources: list[Source] = Field(default_factory=list)
    metadata: ResponseMetadata