import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Get one post
response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
print("Status code:", response.status_code)  # 200 means OK

post = response.json()  # JSON -> Python dict
print("Title:", post["title"])

# 2. Get a list of posts
response = requests.get(f"{BASE_URL}/posts", timeout=10)
posts = response.json()  # JSON -> Python list of dicts
print("\nTotal posts:", len(posts))

for p in posts[:5]:  # first 5 only
    print(p["id"], "-", p["title"])

# 3. Handle errors (this post does not exist)
try:
    response = requests.get(f"{BASE_URL}/posts/99999", timeout=10)
    response.raise_for_status()  # raises an error for 404, 500, ...
    print(response.json())
except requests.RequestException as e:
    print("\nRequest failed:", e)
