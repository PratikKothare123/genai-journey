from fastapi import FastAPI, Depends
from services import AIService

app = FastAPI()


def get_ai_service():
    return AIService()


@app.post("/ai/ask")
async def ask_ai(
    question: str,
    ai: AIService = Depends(get_ai_service)
):
    answer = await ai.generate_answer(question)

    return {"answer": answer}


@app.post("/ai/summarize")
async def summarize(
    text: str,
    ai: AIService = Depends(get_ai_service)
):
    result = await ai.summarize(text)

    return {"summary": result}