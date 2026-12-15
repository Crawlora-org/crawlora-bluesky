import os

from crawlora_bluesky import BlueskyClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with BlueskyClient(api_key=api_key) as client:
    profile = client.profile(actor='bsky.app')
    print('profile', profile)
    author_feed = client.author_feed(actor='bsky.app', limit=3)
    print('author_feed', author_feed)
