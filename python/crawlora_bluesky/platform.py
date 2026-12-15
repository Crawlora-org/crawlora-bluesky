"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class BlueskyClient(CrawloraClient):
    """Synchronous Bluesky API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-bluesky-python/0.1.0')
        super().__init__(*args, **kwargs)

    def author_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-author-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def followers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-followers', params, response_type=response_type, timeout=timeout, headers=headers)

    def follows(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-follows', params, response_type=response_type, timeout=timeout, headers=headers)

    def post_likes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-post-likes', params, response_type=response_type, timeout=timeout, headers=headers)

    def post_quotes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-post-quotes', params, response_type=response_type, timeout=timeout, headers=headers)

    def post_reposted_by(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-post-reposted-by', params, response_type=response_type, timeout=timeout, headers=headers)

    def post_thread(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-post-thread', params, response_type=response_type, timeout=timeout, headers=headers)

    def posts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-posts', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-profile', params, response_type=response_type, timeout=timeout, headers=headers)

    def search_actors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-search-actors', params, response_type=response_type, timeout=timeout, headers=headers)

    def trending_topics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('bluesky-trending-topics', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncBlueskyClient(AsyncCrawloraClient):
    """Asynchronous Bluesky API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-bluesky-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def author_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-author-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def followers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-followers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def follows(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-follows', params, response_type=response_type, timeout=timeout, headers=headers)

    async def post_likes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-post-likes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def post_quotes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-post-quotes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def post_reposted_by(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-post-reposted-by', params, response_type=response_type, timeout=timeout, headers=headers)

    async def post_thread(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-post-thread', params, response_type=response_type, timeout=timeout, headers=headers)

    async def posts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-posts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-profile', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search_actors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-search-actors', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trending_topics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('bluesky-trending-topics', params, response_type=response_type, timeout=timeout, headers=headers)
