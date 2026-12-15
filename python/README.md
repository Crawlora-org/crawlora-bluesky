# crawlora-bluesky — Bluesky API client for Python

Python client for Crawlora's hosted Bluesky API. It exposes 11 API endpoints covering public profiles, feeds, social graphs, post threads, and trending topics. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-python-homepage); the package does not run a browser or scrape
Bluesky locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Bluesky or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-python-pricing)

## Install

```sh
python -m pip install crawlora-bluesky
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_bluesky import BlueskyClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with BlueskyClient(api_key=api_key) as client:
    result_1 = client.profile(actor='bsky.app')
    print(result_1)
    result_2 = client.author_feed(actor='bsky.app', limit=3)
    print(result_2)
```

The package also exports `Client` as an alias for `BlueskyClient`. Operation
methods are available directly in snake_case and through the `bluesky`
group. The async package client is `AsyncBlueskyClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_bluesky import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.profile(actor='bsky.app')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/examples/python.py) for a complete usage example.

## Supported Bluesky API endpoints

This package exposes every route below through direct snake_case methods and the `bluesky` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/bluesky/author-feed` | `bluesky-author-feed` | A Bluesky account's posts |
| `GET` | `/bluesky/followers` | `bluesky-followers` | A Bluesky account's followers |
| `GET` | `/bluesky/follows` | `bluesky-follows` | Accounts a Bluesky account follows |
| `GET` | `/bluesky/post-likes` | `bluesky-post-likes` | List actors who liked a Bluesky post |
| `GET` | `/bluesky/post-quotes` | `bluesky-post-quotes` | List quotes of a Bluesky post |
| `GET` | `/bluesky/post-reposted-by` | `bluesky-post-reposted-by` | List actors who reposted a Bluesky post |
| `GET` | `/bluesky/post-thread` | `bluesky-post-thread` | A Bluesky post and its reply tree |
| `GET` | `/bluesky/posts` | `bluesky-posts` | Look up Bluesky posts in a batch |
| `GET` | `/bluesky/profile` | `bluesky-profile` | A Bluesky account's full public profile |
| `GET` | `/bluesky/search-actors` | `bluesky-search-actors` | Search Bluesky accounts |
| `GET` | `/bluesky/trending-topics` | `bluesky-trending-topics` | Bluesky's current trending topics |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
