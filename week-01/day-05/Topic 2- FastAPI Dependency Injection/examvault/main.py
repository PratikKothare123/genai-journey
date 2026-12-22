from fastapi import Depends, FastAPI
from dependencies import get_ai_service, get_current_user, require_student
from schemas import (
    AIQuestionRequest,
    AIQuestionResponse,
    StudentDashboardResponse,
)
from services import AIService

app = FastAPI(title="ExamVault API", version="1.0.0")


@app.post("/ai/ask", response_model=AIQuestionResponse)
async def ask_ai(
    request: AIQuestionRequest,
    ai_service: AIService = Depends(get_ai_service),
    current_user: dict = Depends(get_current_user),
):
    answer = ai_service.generate_answer(request.question, request.subject)
    return {
        "question": request.question,
        "subject": request.subject,
        "answer": answer,
        "asked_by": current_user["username"],
    }


@app.get("/student/dashboard", response_model=StudentDashboardResponse)
async def student_dashboard(student: dict = Depends(require_student)):
    return {
        "message": f"Welcome back, {student['username']}!",
        "student_name": student["username"],
        "role": student["role"],
        "enrolled_subjects": ["DBMS", "Java", "Python", "GenAI"],
    }