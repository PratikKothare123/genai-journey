import asyncio
import time

async def fetch_gemini():
    print("Gemini started")
    await asyncio.sleep(2)
    print("Gemini completed")

async def fetch_database():
    print("Database started")
    await asyncio.sleep(2)
    print("Database completed")

async def main():
    start = time.time()

    task1 = asyncio.create_task(fetch_gemini())
    task2 = asyncio.create_task(fetch_database())

    await task1
    await task2

    print("Total time:", time.time() - start)

asyncio.run(main())
