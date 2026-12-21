from fastapi import FastAPI, HTTPException, status
from schemas import AIQuestionRequest, AIQuestionResponse
import asyncio

app = FastAPI(title="Mini GenAI API")

# Mock available documents for 404 testing
AVAILABLE_DOCUMENTS = {
    "DBMS_Notes.pdf": {"subject": "DBMS", "pages": 42},
    "Java_Basics.pdf": {"subject": "Java", "pages": 65},
    "Python_GenAI.pdf": {"subject": "Python", "pages": 50},
}

async def generate_ai_answer(question: str, model: str,subject: str)->dict:
    # Mock AI response for learning purposes.
    # Replace this function with a real LLM API call later.
    await asyncio.sleep(1)

    return {
        "answer": f"AI explanation for: {question}",
        "sources": [
            {
                "filename": "DBMS_Notes.pdf",
                "page": 10
            }
        ],
        "metadata": {
            "model": model,
            "tokens_used": 120
        },
        "subject": subject,
        "confidence": 0.2
    }


@app.get("/")
async def home():
    return {"message": "GenAI API is running"}


@app.post(
    "/ai/ask",
    response_model=AIQuestionResponse,
    status_code=status.HTTP_200_OK
)
async def ask_question(request: AIQuestionRequest):

    try:
        result = await generate_ai_answer(
            request.question,
            request.model,
            request.subject,
        )

        return result

    except TimeoutError:
        raise HTTPException(
            status_code=504,
            detail="AI provider request timed out"
        )

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable"
        )
        
@app.get("/ai/model/{model_name}")
async def check_model(model_name: str):

    if model_name not in ["gemini", "openai"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported AI model"
        )

    return {"message": "Model is supported"}


@app.get("/documents/{filename}")
async def get_document(filename: str):
    if filename not in AVAILABLE_DOCUMENTS:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Document '{filename}' not found",
        )
    return {"filename": filename, **AVAILABLE_DOCUMENTS[filename]}