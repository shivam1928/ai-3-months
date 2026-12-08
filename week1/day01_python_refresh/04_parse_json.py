import json
from dataclasses import dataclass, asdict
from pathlib import Path

import requests


# A class that describes one post (like a typed dict)
@dataclass
class Post:
    id: int
    user_id: int
    title: str


# 1. Fetch JSON from the API
response = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=10)
response.raise_for_status()
data = response.json()  # list of dicts

# 2. Turn each dict into a Post object
posts = [Post(id=d["id"], user_id=d["userId"], title=d["title"]) for d in data]
print("First post:", posts[0])
print("Its title:", posts[0].title)  # use .title, not ["title"]

# 3. Filter: keep only posts by user 1
user1_posts = [p for p in posts if p.user_id == 1]
print("\nUser 1 has", len(user1_posts), "posts")

# 4. Save them to a JSON file
out_file = Path(__file__).parent / "data" / "user1_posts.json"
with open(out_file, "w") as f:
    json.dump([asdict(p) for p in user1_posts], f, indent=2)  # Post -> dict -> JSON
print("Saved to", out_file.name)

# 5. Read the file back to check
with open(out_file) as f:
    loaded = json.load(f)  # JSON -> list of dicts
print("Read back", len(loaded), "posts. First title:", loaded[0]["title"])
