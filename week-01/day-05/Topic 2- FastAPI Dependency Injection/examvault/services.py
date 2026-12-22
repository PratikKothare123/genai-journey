class AIService:
    def __init__(self, model_name: str = "gemini-mock"):
        self.model_name = model_name

    def generate_answer(self, question: str, subject: str) -> str:
        # Mock LLM response for testing architecture before connecting Gemini/OpenAI
        return (
            f"[{self.model_name}] Mock answer for '{question}' "
            f"under subject {subject}."
        )