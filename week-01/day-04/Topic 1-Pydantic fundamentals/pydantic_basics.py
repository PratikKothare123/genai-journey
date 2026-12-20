from pydantic import BaseModel
from pydantic import ValidationError
from fastapi import FastAPI

app = FastAPI()

class QuestionRequest(BaseModel):
    question: str
    subject: str
    model: str
    max_tokens: int

try:
    request = QuestionRequest(
        question="Explain RAG",
        subject="AI",
        model="gemini",
        max_tokens="500"
    )
except ValidationError as error:
    print(error)
# @app.get("/")
# async def printname():
#     return{
#         "pratik Home Page"
#     }
# @app.post("/ask")
# async def ask_question(request: QuestionRequest):

#     return {
#         "question": request.question,
#         "subject": request.subject,
#         "model": request.model,
#         "max_tokens": request.max_tokens
#     }
    
print(request)
print(request.question)
print(request.model)
print(request.subject)