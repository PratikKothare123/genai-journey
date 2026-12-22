class AIService:

    async def generate_answer(self, question: str):
        # Mock response for learning
        return f"AI generated answer for: {question}"

    async def summarize(self, text: str):
        return f"Summary of: {text}"