"""Typed Bluesky client for the Crawlora hosted API."""

from .platform import BlueskyClient, AsyncBlueskyClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = BlueskyClient
AsyncClient = AsyncBlueskyClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Bluesky'
PLATFORM = 'bluesky'
CONTRACT_REVISION = 'sha256:bae1df4ad0adad125f014be101c10df9d3efdeb80d21c86b2a27ba0687911102'

__all__ = [
    "BlueskyClient", "AsyncBlueskyClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
