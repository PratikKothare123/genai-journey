import httpx
import time

def fetch_api(url):
    response = httpx.get(url)
    response.raise_for_status()
    return response.json()

start = time.time()

users = fetch_api("https://jsonplaceholder.typicode.com/users/1")
posts= fetch_api("https://jsonplaceholder.typicode.com/posts/1")

print(users)
print(posts)

print("Total Time: ",time.time()-start)