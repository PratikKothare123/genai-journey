from fastapi import FastAPI, HTTPException, Query, status
from schemas import AIQuestionRequest, AIQuestionResponse, Question

app = FastAPI(title="ExamVault API", version="1.0.0")

# In-memory mock database
questions_db: list[dict] = [
    {"id": 1, "subject": "DBMS", "year": 2024, "text": "Explain normalization up to 3NF."},
    {"id": 2, "subject": "DBMS", "year": 2025, "text": "Differentiate between ACID and BASE properties."},
    {"id": 3, "subject": "Java", "year": 2024, "text": "Explain multithreading and lifecycle of a thread."},
    {"id": 4, "subject": "Python", "year": 2025, "text": "What are decorators and generators in Python?"},
]


@app.get("/api/questions", response_model=list[Question])
async def get_all_questions():
    return questions_db


@app.get("/api/questions/{question_id}", response_model=Question)
async def get_question(question_id: int):
    for q in questions_db:
        if q["id"] == question_id:
            return q
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Question with ID {question_id} not found",
    )


@app.get("/api/search", response_model=list[Question])
async def search_questions(
    subject: str | None = Query(default=None, description="Filter by subject (e.g., DBMS)"),
    year: int | None = Query(default=None, description="Filter by year (e.g., 2025)"),
):
    results = questions_db 

    if subject:
        results = [q for q in results if q["subject"].lower() == subject.strip().lower()]

    if year is not None:
        results = [q for q in results if q["year"] == year]

    return results


@app.post(
    "/api/ai/ask",
    response_model=AIQuestionResponse,
    status_code=status.HTTP_200_OK,
)
async def ask_ai(request: AIQuestionRequest):
    return {
        "question": request.question,
        "subject": request.subject,
        "model": request.model,
        "answer": f"Simulated {request.model} answer for '{request.question}' under {request.subject}.",
    }


@app.delete("/api/questions/{question_id}", status_code=status.HTTP_200_OK)
async def delete_question(question_id: int):
    for index, q in enumerate(questions_db):
        if q["id"] == question_id:
            deleted = questions_db.pop(index)
            return {"message": "Question deleted successfully", "deleted": deleted}

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Question with ID {question_id} not found",
    )