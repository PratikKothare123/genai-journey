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

    await fetch_gemini()
    await fetch_database()

    print("Total time:", time.time() - start)

asyncio.run(main())