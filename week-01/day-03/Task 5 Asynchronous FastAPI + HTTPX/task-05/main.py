import asyncio
import httpx
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
async def home():
    return {
        "message": "Welcome to GenAI Backend"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }
    
@app.get("/Pratik")
async def name_print():
    return{
        "name":"Pratik Kothare"
    }
    
@app.get("/ai")
async def generate_response():

    await asyncio.sleep(3)

    return {
        "response": "This is an AI generated response"
    }
    
@app.get("/users/{user_id}")
async def get_user(user_id: int):

    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:

            response = await client.get(url)
            response.raise_for_status()

            user = response.json()

            return {
                "name": user["name"],
                "email": user["email"],
                "city": user["address"]["city"]
            }

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="External API timed out"
        )

    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=502,
            detail="External API returned an error"
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to external API"
        )
# Build a GenAI-style POST endpoint   
 
class QuestionRequest(BaseModel):
    question: str

@app.post("/ask")
async def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    return {
        "question": question,
        "answer": "RAG combines information retrieval with LLM generation."
    }