import asyncio

semaphore = asyncio.Semaphore(3)

async def call_ai_api(user_id):

    async with semaphore:

        print(f"User {user_id}: Request started")

        await asyncio.sleep(2)

        print(f"User {user_id}: Request completed")

async def main():

    tasks = [
        call_ai_api(i)
        for i in range(1, 11)
    ]

    await asyncio.gather(*tasks)

asyncio.run(main())