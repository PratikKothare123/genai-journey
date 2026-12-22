from pydantic import BaseModel, Field


class AIQuestionRequest(BaseModel):
    question: str = Field(min_length=5, max_length=1000)
    subject: str = Field(default="DBMS")


class AIQuestionResponse(BaseModel):
    question: str
    subject: str
    answer: str
    asked_by: str


class StudentDashboardResponse(BaseModel):
    message: str
    student_name: str
    role: str
    enrolled_subjects: list[str]