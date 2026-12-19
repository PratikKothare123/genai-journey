import asyncio

async def fetch_gemini():
    print("Calling Gemini API...")
    await asyncio.sleep(2)
    return "RAG combines retrieval with generation."

async def fetch_mongodb():
    print("Fetching user from MongoDB...")
    await asyncio.sleep(1)
    return {"user": "Pratik"}

async def search_vector_db():
    print("Searching vector database...")
    await asyncio.sleep(2)
    return ["RAG document 1", "RAG document 2"]

async def main():

    gemini, user, documents = await asyncio.gather(
        fetch_gemini(),
        fetch_mongodb(),
        search_vector_db()
    )

    print("\n--- Final Results ---")
    print("Gemini:", gemini)
    print("User:", user)
    print("Documents:", documents)

asyncio.run(main())