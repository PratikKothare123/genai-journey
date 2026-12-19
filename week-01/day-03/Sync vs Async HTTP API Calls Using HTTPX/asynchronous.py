import asyncio
import httpx
import time

async def fetch_api(client, url):
    response = await client.get(url)
    response.raise_for_status()
    return response.json()

async def main():

    async with httpx.AsyncClient() as client:

        start = time.time()

        results = await asyncio.gather(
            fetch_api(client, "https://jsonplaceholder.typicode.com/users/1"),
            fetch_api(client, "https://jsonplaceholder.typicode.com/posts/1")
        )

        print(results)
        print("Total time:", time.time() - start)

asyncio.run(main())