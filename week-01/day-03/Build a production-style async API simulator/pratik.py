import asyncio
from contextlib import asynccontextmanager
import time
import httpx
from fastapi import FastAPI

BASE_URL = "https://jsonplaceholder.typicode.com/users"
MAX_CONCURRENT_REQUESTS = 3
REQUEST_TIMEOUT = 5.0


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: create a single reusable AsyncClient with configured timeout
    timeout = httpx.Timeout(REQUEST_TIMEOUT)
    app.state.http_client = httpx.AsyncClient(timeout=timeout)
    print("[STARTUP] Reusable httpx.AsyncClient initialized.")
    try:
        yield
    finally:
        # Shutdown: cleanly close all open connections
        await app.state.http_client.aclose()
        print("[SHUTDOWN] httpx.AsyncClient closed.")


app = FastAPI(
    title="Production-Style Async API Simulator",
    description="Fetches users 1–10 concurrently with Semaphore throttling and structured error handling.",
    version="1.0.0",
    lifespan=lifespan,
)


async def fetch_user(
    user_id: int,
    client: httpx.AsyncClient,
    semaphore: asyncio.Semaphore,
) -> dict:
    url = f"{BASE_URL}/{user_id}"

    # Only 3 coroutines can enter this block at the same time
    async with semaphore:
        try:
            response = await client.get(url)
            response.raise_for_status()
            data = response.json()
            return {
                "ok": True,
                "user": {
                    "id": data["id"],
                    "name": data["name"],
                    "email": data["email"],
                    "city": data["address"]["city"],
                },
            }
        except httpx.TimeoutException:
            return {
                "ok": False,
                "error": {
                    "user_id": user_id,
                    "type": "TimeoutError",
                    "detail": f"Request timed out after {REQUEST_TIMEOUT}s",
                },
            }
        except httpx.HTTPStatusError as e:
            return {
                "ok": False,
                "error": {
                    "user_id": user_id,
                    "type": "HTTPStatusError",
                    "status_code": e.response.status_code,
                    "detail": f"Upstream returned HTTP {e.response.status_code}",
                },
            }
        except httpx.RequestError as e:
            return {
                "ok": False,
                "error": {
                    "user_id": user_id,
                    "type": "NetworkError",
                    "detail": str(e),
                },
            }


@app.get("/users")
async def get_users():
    start = time.perf_counter()
    client: httpx.AsyncClient = app.state.http_client
    semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)

    user_ids = range(1, 11)
    tasks = [fetch_user(uid, client, semaphore) for uid in user_ids]
    results = await asyncio.gather(*tasks)

    successful_users = [r["user"] for r in results if r["ok"]]
    failed_requests = [r["error"] for r in results if not r["ok"]]
    elapsed = round(time.perf_counter() - start, 3)

    return {
        "summary": {
            "requested": len(user_ids),
            "succeeded": len(successful_users),
            "failed": len(failed_requests),
            "max_concurrency": MAX_CONCURRENT_REQUESTS,
            "elapsed_seconds": elapsed,
        },
        "users": successful_users,
        "failed_requests": failed_requests,
    }