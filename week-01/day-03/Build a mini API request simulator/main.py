import asyncio
import time

async def fetch_gemini():
    print("Gemini request started")
    await asyncio.sleep(2)
    print("Gemini request completed")
    
async def fetch_openai():
    print("OpenAI request started")
    await asyncio.sleep(2)
    print("OpenAI request completed")
    
async def fetch_database():
    print("Database request started")
    await asyncio.sleep(2)
    print("Database request completed")
    
async def main():
    start = time.time()
    
    task1 = asyncio.create_task(fetch_gemini())
    task2 = asyncio.create_task(fetch_openai())
    task3 = asyncio.create_task(fetch_database())
    
    await task1
    await task2
    await task3
    
    print("Total Time: approximately ", time.time()-start)
    
asyncio.run(main())