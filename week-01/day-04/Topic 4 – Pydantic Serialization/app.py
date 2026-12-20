from pydantic import BaseModel, Field

class AIResponse(BaseModel):
    answer: str
    model: str
    tokens_used: int = Field(ge=0)
    sources: list[str] = Field(default_factory=list)
    
response = AIResponse(
    answer="RAG combines retrieval with generation.",
    model="gemini",
    tokens_used=120,
    sources=["document1.pdf", "document2.pdf"]
)



# print(response)

#Model to Dictionary
response_dict = response.model_dump()

print(response_dict)
print(type(response_dict))

#Model to JSON String
response_json = response.model_dump_json()

print(response_json)
print(type(response_json))


#Dictionary to Model
ai_data = {
    "answer": "Embeddings represent text as vectors.",
    "model": "gemini",
    "tokens_used": 95,
    "sources": ["embeddings.pdf"]
}

validated_response = AIResponse.model_validate(ai_data)

print(validated_response.answer)
print(type(validated_response))



# JSON String to Model
llm_json = """
{
    "answer": "RAG retrieves relevant documents before generating an answer.",
    "model": "gemini",
    "tokens_used": 150,
    "sources": ["rag_notes.pdf"]
}
"""

validated_response = AIResponse.model_validate_json(llm_json)

print(validated_response.answer)
print(validated_response.tokens_used)