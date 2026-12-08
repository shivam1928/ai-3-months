"""Fetch a user's posts, count their most common words, save a summary.

Run:  python3 05_combined.py --user 1 --top 5
"""
import argparse
import json
from collections import Counter
from pathlib import Path

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
STOP_WORDS = {"a", "the", "et", "est", "in", "of", "and", "is"}  # words to ignore


def fetch_posts(user_id: int) -> list[dict]:
    """Get all posts of one user from the API."""
    response = requests.get(f"{BASE_URL}/posts", params={"userId": user_id}, timeout=10)
    response.raise_for_status()
    return response.json()


def clean_words(text: str) -> list[str]:
    """Lowercase, split, and keep only letters/digits (like script 2)."""
    words = []
    for word in text.lower().split():
        clean = "".join(ch for ch in word if ch.isalnum())
        if clean and clean not in STOP_WORDS:
            words.append(clean)
    return words


def main() -> None:
    # 1. Read options from the command line
    parser = argparse.ArgumentParser(description="Word stats for a user's posts")
    parser.add_argument("--user", type=int, default=1, help="user id (1-10)")
    parser.add_argument("--top", type=int, default=10, help="how many top words")
    args = parser.parse_args()

    # 2. Fetch posts (handle network errors)
    try:
        posts = fetch_posts(args.user)
    except requests.RequestException as e:
        print("Request failed:", e)
        return

    if not posts:
        print("No posts found for user", args.user)
        return

    # 3. Join all titles + bodies and count words
    all_text = " ".join(p["title"] + " " + p["body"] for p in posts)
    top_words = Counter(clean_words(all_text)).most_common(args.top)

    # 4. Build a summary dict
    summary = {
        "user_id": args.user,
        "post_count": len(posts),
        "top_words": [{"word": w, "count": c} for w, c in top_words],
    }

    # 5. Print it and save it as JSON
    print(json.dumps(summary, indent=2))
    out_file = Path(__file__).parent / "data" / f"summary_user{args.user}.json"
    with open(out_file, "w") as f:
        json.dump(summary, f, indent=2)
    print("Saved to", out_file.name)


# Run main() only when this file is run directly (not when imported)
if __name__ == "__main__":
    main()
