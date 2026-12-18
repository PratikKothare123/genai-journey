from decorators import log_execution


class AIQuestionProcessor:
    def __init__(self, model_name: str, max_tokens: int):
        self.model_name = model_name
        self.max_tokens = max_tokens

    @log_execution
    def process_question(self, question: str) -> dict:
        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        cleaned_question = question.strip()
        word_count = len(cleaned_question.split())
        character_count = len(cleaned_question)

        return {
            "model": self.model_name,
            "question": cleaned_question,
            "word_count": word_count,
            "character_count": character_count,
            "max_tokens": self.max_tokens,
        }

