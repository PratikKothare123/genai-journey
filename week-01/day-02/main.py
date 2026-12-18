from processor import AIQuestionProcessor
from generators import stream_ai_response

# 1. Initialize the processor
processor = AIQuestionProcessor(model_name="gemini", max_tokens=500)

# 2. Process the question (logging decorator runs automatically)
result = processor.process_question("   Explain RAG   ")
print("Result:", result)

# 3. Stream a sample AI response
sample_response = "RAG improves AI response accuracy"
print("Streaming: ", end="")
for chunk in stream_ai_response(sample_response):
    print(chunk, end=" ", flush=True)
print()