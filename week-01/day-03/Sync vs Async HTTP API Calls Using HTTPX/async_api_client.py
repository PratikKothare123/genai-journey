import asyncio
import time
import httpx

BASE_URL = "https://jsonplaceholder.typicode.com/users"


async def fetch_user(user_id: int, client: httpx.AsyncClient) -> dict | None:
    url = f"{BASE_URL}/{user_id}"
    try:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        print(f"[TIMEOUT] Request timed out for user ID {user_id}")
        return None
    except httpx.HTTPStatusError as e:
        print(f"[HTTP ERROR] User ID {user_id} failed with status {e.response.status_code}")
        return None
    except httpx.RequestError as e:
        print(f"[REQUEST ERROR] User ID {user_id} failed: {e}")
        return None


async def main():
    start = time.perf_counter()

    async with httpx.AsyncClient(timeout=5.0) as client:
        results = await asyncio.gather(
            fetch_user(1, client),
            fetch_user(2, client),
            fetch_user(3, client),
        )

    for user in results:
        if user:
            name = user["name"]
            email = user["email"]
            city = user["address"]["city"]
            print(f"Name: {name} | Email: {email} | City: {city}")

    elapsed = time.perf_counter() - start
    print(f"\nTotal time: {elapsed:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())