from processor import AIQuestionProcessor
from generators import stream_ai_response


def generate_answer(question: str) -> str:
    return f"AI response: You asked about {question}. This is a simulated GenAI response."


def main():
    processor = AIQuestionProcessor(model_name="gemini", max_tokens=500)
    user_question = input("Enter your question: ")
    print()

    try:
        processed = processor.process_question(user_question)
        print()
        print("Question processed successfully!")
        print(f"Model: {processed['model']}")
        print(f"Word count: {processed['word_count']}")
        print()
        print("AI Response:")

        simulated_response = generate_answer(processed["question"])
        for chunk in stream_ai_response(simulated_response):
            print(chunk, end=" ", flush=True)
        print()

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()