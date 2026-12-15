from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelBlueskyTrendingTopicsResponseDoc = TypedDict('ModelBlueskyTrendingTopicsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskyTrendingTopicsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskyTrendingTopicsResponse = TypedDict('ModelBlueskyTrendingTopicsResponse', {
    'suggested': NotRequired[list[ModelBlueskyTrendingTopic]],
    'topics': NotRequired[list[ModelBlueskyTrendingTopic]],
}, total=False)

ModelBlueskyTrendingTopic = TypedDict('ModelBlueskyTrendingTopic', {
    'link': NotRequired[str],
    'topic': NotRequired[str],
}, total=False)

ModelBlueskySearchActorsResponseDoc = TypedDict('ModelBlueskySearchActorsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskySearchActorsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskySearchActorsResponse = TypedDict('ModelBlueskySearchActorsResponse', {
    'actors': NotRequired[list[ModelBlueskyActor]],
    'cursor': NotRequired[str],
}, total=False)

ModelBlueskyActor = TypedDict('ModelBlueskyActor', {
    'avatar_url': NotRequired[str],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'did': NotRequired[str],
    'display_name': NotRequired[str],
    'handle': NotRequired[str],
}, total=False)

ModelBlueskyProfileResponseDoc = TypedDict('ModelBlueskyProfileResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskyProfile],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskyProfile = TypedDict('ModelBlueskyProfile', {
    'avatar_url': NotRequired[str],
    'banner_url': NotRequired[str],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'did': NotRequired[str],
    'display_name': NotRequired[str],
    'followers_count': NotRequired[int],
    'follows_count': NotRequired[int],
    'handle': NotRequired[str],
    'indexed_at': NotRequired[str],
    'posts_count': NotRequired[int],
}, total=False)

ModelBlueskyPostsResponseDoc = TypedDict('ModelBlueskyPostsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskyPostsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskyPostsResponse = TypedDict('ModelBlueskyPostsResponse', {
    'posts': NotRequired[list[ModelBlueskyPost]],
}, total=False)

ModelBlueskyPost = TypedDict('ModelBlueskyPost', {
    'author': NotRequired[ModelBlueskyActor],
    'cid': NotRequired[str],
    'created_at': NotRequired[str],
    'external': NotRequired[ModelBlueskyPostEmbedExternal],
    'images': NotRequired[list[ModelBlueskyPostEmbedImage]],
    'indexed_at': NotRequired[str],
    'langs': NotRequired[list[str]],
    'like_count': NotRequired[int],
    'quote_count': NotRequired[int],
    'quoted_post_uri': NotRequired[str],
    'reply_count': NotRequired[int],
    'repost_count': NotRequired[int],
    'text': NotRequired[str],
    'uri': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBlueskyPostEmbedImage = TypedDict('ModelBlueskyPostEmbedImage', {
    'alt': NotRequired[str],
    'fullsize_url': NotRequired[str],
    'thumb_url': NotRequired[str],
}, total=False)

ModelBlueskyPostEmbedExternal = TypedDict('ModelBlueskyPostEmbedExternal', {
    'description': NotRequired[str],
    'thumb_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBlueskyPostThreadResponseDoc = TypedDict('ModelBlueskyPostThreadResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskyPostThreadResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskyPostThreadResponse = TypedDict('ModelBlueskyPostThreadResponse', {
    'thread': NotRequired[ModelBlueskyThreadPost],
}, total=False)

ModelBlueskyThreadPost = TypedDict('ModelBlueskyThreadPost', {
    'post': NotRequired[ModelBlueskyPost],
    'replies': NotRequired[list[ModelBlueskyThreadPost]],
}, total=False)

ModelBlueskyPostActorsResponseDoc = TypedDict('ModelBlueskyPostActorsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskyPostActorsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskyPostActorsResponse = TypedDict('ModelBlueskyPostActorsResponse', {
    'actors': NotRequired[list[ModelBlueskyActor]],
    'cursor': NotRequired[str],
}, total=False)

ModelBlueskyPostQuotesResponseDoc = TypedDict('ModelBlueskyPostQuotesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskyPostQuotesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskyPostQuotesResponse = TypedDict('ModelBlueskyPostQuotesResponse', {
    'cursor': NotRequired[str],
    'posts': NotRequired[list[ModelBlueskyPost]],
}, total=False)

ModelBlueskyFollowsResponseDoc = TypedDict('ModelBlueskyFollowsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskyFollowsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskyFollowsResponse = TypedDict('ModelBlueskyFollowsResponse', {
    'cursor': NotRequired[str],
    'follows': NotRequired[list[ModelBlueskyActor]],
    'subject': NotRequired[ModelBlueskyActor],
}, total=False)

ModelBlueskyFollowersResponseDoc = TypedDict('ModelBlueskyFollowersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskyFollowersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskyFollowersResponse = TypedDict('ModelBlueskyFollowersResponse', {
    'cursor': NotRequired[str],
    'followers': NotRequired[list[ModelBlueskyActor]],
    'subject': NotRequired[ModelBlueskyActor],
}, total=False)

ModelBlueskyAuthorFeedResponseDoc = TypedDict('ModelBlueskyAuthorFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBlueskyAuthorFeedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBlueskyAuthorFeedResponse = TypedDict('ModelBlueskyAuthorFeedResponse', {
    'cursor': NotRequired[str],
    'posts': NotRequired[list[ModelBlueskyPost]],
}, total=False)

BlueskyAuthorFeedResponse = ModelBlueskyAuthorFeedResponseDoc
BlueskyAuthorFeedParams = TypedDict('BlueskyAuthorFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyFollowersResponse = ModelBlueskyFollowersResponseDoc
BlueskyFollowersParams = TypedDict('BlueskyFollowersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyFollowsResponse = ModelBlueskyFollowsResponseDoc
BlueskyFollowsParams = TypedDict('BlueskyFollowsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostLikesResponse = ModelBlueskyPostActorsResponseDoc
BlueskyPostLikesParams = TypedDict('BlueskyPostLikesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostQuotesResponse = ModelBlueskyPostQuotesResponseDoc
BlueskyPostQuotesParams = TypedDict('BlueskyPostQuotesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostRepostedByResponse = ModelBlueskyPostActorsResponseDoc
BlueskyPostRepostedByParams = TypedDict('BlueskyPostRepostedByParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostThreadResponse = ModelBlueskyPostThreadResponseDoc
BlueskyPostThreadParams = TypedDict('BlueskyPostThreadParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'uri': Required[str],
    'depth': NotRequired[int],
}, total=False)

BlueskyPostsResponse = ModelBlueskyPostsResponseDoc
BlueskyPostsParams = TypedDict('BlueskyPostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'uris': Required[list[str]],
}, total=False)

BlueskyProfileResponse = ModelBlueskyProfileResponseDoc
BlueskyProfileParams = TypedDict('BlueskyProfileParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'actor': Required[str],
}, total=False)

BlueskySearchActorsResponse = ModelBlueskySearchActorsResponseDoc
BlueskySearchActorsParams = TypedDict('BlueskySearchActorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyTrendingTopicsResponse = ModelBlueskyTrendingTopicsResponseDoc
BlueskyTrendingTopicsParams = TypedDict('BlueskyTrendingTopicsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class BlueskyGroup:
    @overload
    def author_feed(self, **params: Unpack[BlueskyAuthorFeedStreamParams]) -> BinaryIO: ...
    @overload
    def author_feed(self, **params: Unpack[BlueskyAuthorFeedTextResponseParams]) -> str: ...
    @overload
    def author_feed(self, **params: Unpack[BlueskyAuthorFeedDefaultParams]) -> BlueskyAuthorFeedResponse: ...
    @overload
    def followers(self, **params: Unpack[BlueskyFollowersStreamParams]) -> BinaryIO: ...
    @overload
    def followers(self, **params: Unpack[BlueskyFollowersTextResponseParams]) -> str: ...
    @overload
    def followers(self, **params: Unpack[BlueskyFollowersDefaultParams]) -> BlueskyFollowersResponse: ...
    @overload
    def follows(self, **params: Unpack[BlueskyFollowsStreamParams]) -> BinaryIO: ...
    @overload
    def follows(self, **params: Unpack[BlueskyFollowsTextResponseParams]) -> str: ...
    @overload
    def follows(self, **params: Unpack[BlueskyFollowsDefaultParams]) -> BlueskyFollowsResponse: ...
    @overload
    def post_likes(self, **params: Unpack[BlueskyPostLikesStreamParams]) -> BinaryIO: ...
    @overload
    def post_likes(self, **params: Unpack[BlueskyPostLikesTextResponseParams]) -> str: ...
    @overload
    def post_likes(self, **params: Unpack[BlueskyPostLikesDefaultParams]) -> BlueskyPostLikesResponse: ...
    @overload
    def post_quotes(self, **params: Unpack[BlueskyPostQuotesStreamParams]) -> BinaryIO: ...
    @overload
    def post_quotes(self, **params: Unpack[BlueskyPostQuotesTextResponseParams]) -> str: ...
    @overload
    def post_quotes(self, **params: Unpack[BlueskyPostQuotesDefaultParams]) -> BlueskyPostQuotesResponse: ...
    @overload
    def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByStreamParams]) -> BinaryIO: ...
    @overload
    def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByTextResponseParams]) -> str: ...
    @overload
    def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByDefaultParams]) -> BlueskyPostRepostedByResponse: ...
    @overload
    def post_thread(self, **params: Unpack[BlueskyPostThreadStreamParams]) -> BinaryIO: ...
    @overload
    def post_thread(self, **params: Unpack[BlueskyPostThreadTextResponseParams]) -> str: ...
    @overload
    def post_thread(self, **params: Unpack[BlueskyPostThreadDefaultParams]) -> BlueskyPostThreadResponse: ...
    @overload
    def posts(self, **params: Unpack[BlueskyPostsStreamParams]) -> BinaryIO: ...
    @overload
    def posts(self, **params: Unpack[BlueskyPostsTextResponseParams]) -> str: ...
    @overload
    def posts(self, **params: Unpack[BlueskyPostsDefaultParams]) -> BlueskyPostsResponse: ...
    @overload
    def profile(self, **params: Unpack[BlueskyProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[BlueskyProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[BlueskyProfileDefaultParams]) -> BlueskyProfileResponse: ...
    @overload
    def search_actors(self, **params: Unpack[BlueskySearchActorsStreamParams]) -> BinaryIO: ...
    @overload
    def search_actors(self, **params: Unpack[BlueskySearchActorsTextResponseParams]) -> str: ...
    @overload
    def search_actors(self, **params: Unpack[BlueskySearchActorsDefaultParams]) -> BlueskySearchActorsResponse: ...
    @overload
    def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsStreamParams]) -> BinaryIO: ...
    @overload
    def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsTextResponseParams]) -> str: ...
    @overload
    def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsDefaultParams]) -> BlueskyTrendingTopicsResponse: ...

OperationId = Literal[
    'bluesky-author-feed',
    'bluesky-followers',
    'bluesky-follows',
    'bluesky-post-likes',
    'bluesky-post-quotes',
    'bluesky-post-reposted-by',
    'bluesky-post-thread',
    'bluesky-posts',
    'bluesky-profile',
    'bluesky-search-actors',
    'bluesky-trending-topics',
]

class CrawloraClient:
    bluesky: BlueskyGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-author-feed'],
        params: BlueskyAuthorFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyAuthorFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-followers'],
        params: BlueskyFollowersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyFollowersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-follows'],
        params: BlueskyFollowsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyFollowsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-post-likes'],
        params: BlueskyPostLikesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostLikesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-post-quotes'],
        params: BlueskyPostQuotesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostQuotesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-post-reposted-by'],
        params: BlueskyPostRepostedByParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostRepostedByResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-post-thread'],
        params: BlueskyPostThreadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostThreadResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-posts'],
        params: BlueskyPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-profile'],
        params: BlueskyProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyProfileResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-search-actors'],
        params: BlueskySearchActorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskySearchActorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['bluesky-trending-topics'],
        params: BlueskyTrendingTopicsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyTrendingTopicsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-author-feed'],
        params: BlueskyAuthorFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyAuthorFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-followers'],
        params: BlueskyFollowersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyFollowersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-follows'],
        params: BlueskyFollowsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyFollowsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-post-likes'],
        params: BlueskyPostLikesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostLikesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-post-quotes'],
        params: BlueskyPostQuotesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostQuotesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-post-reposted-by'],
        params: BlueskyPostRepostedByParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostRepostedByResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-post-thread'],
        params: BlueskyPostThreadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostThreadResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-posts'],
        params: BlueskyPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyPostsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-profile'],
        params: BlueskyProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyProfileResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-search-actors'],
        params: BlueskySearchActorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskySearchActorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['bluesky-trending-topics'],
        params: BlueskyTrendingTopicsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BlueskyTrendingTopicsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class BlueskyClient(CrawloraClient):
    def __enter__(self) -> BlueskyClient: ...
    @overload
    def author_feed(self, **params: Unpack[BlueskyAuthorFeedStreamParams]) -> BinaryIO: ...
    @overload
    def author_feed(self, **params: Unpack[BlueskyAuthorFeedTextResponseParams]) -> str: ...
    @overload
    def author_feed(self, **params: Unpack[BlueskyAuthorFeedDefaultParams]) -> BlueskyAuthorFeedResponse: ...
    @overload
    def followers(self, **params: Unpack[BlueskyFollowersStreamParams]) -> BinaryIO: ...
    @overload
    def followers(self, **params: Unpack[BlueskyFollowersTextResponseParams]) -> str: ...
    @overload
    def followers(self, **params: Unpack[BlueskyFollowersDefaultParams]) -> BlueskyFollowersResponse: ...
    @overload
    def follows(self, **params: Unpack[BlueskyFollowsStreamParams]) -> BinaryIO: ...
    @overload
    def follows(self, **params: Unpack[BlueskyFollowsTextResponseParams]) -> str: ...
    @overload
    def follows(self, **params: Unpack[BlueskyFollowsDefaultParams]) -> BlueskyFollowsResponse: ...
    @overload
    def post_likes(self, **params: Unpack[BlueskyPostLikesStreamParams]) -> BinaryIO: ...
    @overload
    def post_likes(self, **params: Unpack[BlueskyPostLikesTextResponseParams]) -> str: ...
    @overload
    def post_likes(self, **params: Unpack[BlueskyPostLikesDefaultParams]) -> BlueskyPostLikesResponse: ...
    @overload
    def post_quotes(self, **params: Unpack[BlueskyPostQuotesStreamParams]) -> BinaryIO: ...
    @overload
    def post_quotes(self, **params: Unpack[BlueskyPostQuotesTextResponseParams]) -> str: ...
    @overload
    def post_quotes(self, **params: Unpack[BlueskyPostQuotesDefaultParams]) -> BlueskyPostQuotesResponse: ...
    @overload
    def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByStreamParams]) -> BinaryIO: ...
    @overload
    def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByTextResponseParams]) -> str: ...
    @overload
    def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByDefaultParams]) -> BlueskyPostRepostedByResponse: ...
    @overload
    def post_thread(self, **params: Unpack[BlueskyPostThreadStreamParams]) -> BinaryIO: ...
    @overload
    def post_thread(self, **params: Unpack[BlueskyPostThreadTextResponseParams]) -> str: ...
    @overload
    def post_thread(self, **params: Unpack[BlueskyPostThreadDefaultParams]) -> BlueskyPostThreadResponse: ...
    @overload
    def posts(self, **params: Unpack[BlueskyPostsStreamParams]) -> BinaryIO: ...
    @overload
    def posts(self, **params: Unpack[BlueskyPostsTextResponseParams]) -> str: ...
    @overload
    def posts(self, **params: Unpack[BlueskyPostsDefaultParams]) -> BlueskyPostsResponse: ...
    @overload
    def profile(self, **params: Unpack[BlueskyProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[BlueskyProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[BlueskyProfileDefaultParams]) -> BlueskyProfileResponse: ...
    @overload
    def search_actors(self, **params: Unpack[BlueskySearchActorsStreamParams]) -> BinaryIO: ...
    @overload
    def search_actors(self, **params: Unpack[BlueskySearchActorsTextResponseParams]) -> str: ...
    @overload
    def search_actors(self, **params: Unpack[BlueskySearchActorsDefaultParams]) -> BlueskySearchActorsResponse: ...
    @overload
    def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsStreamParams]) -> BinaryIO: ...
    @overload
    def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsTextResponseParams]) -> str: ...
    @overload
    def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsDefaultParams]) -> BlueskyTrendingTopicsResponse: ...

class AsyncBlueskyClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncBlueskyClient: ...
    bluesky: _AsyncBlueskyGroup
    @overload
    async def author_feed(self, **params: Unpack[BlueskyAuthorFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def author_feed(self, **params: Unpack[BlueskyAuthorFeedTextResponseParams]) -> str: ...
    @overload
    async def author_feed(self, **params: Unpack[BlueskyAuthorFeedDefaultParams]) -> BlueskyAuthorFeedResponse: ...
    @overload
    async def followers(self, **params: Unpack[BlueskyFollowersStreamParams]) -> BinaryIO: ...
    @overload
    async def followers(self, **params: Unpack[BlueskyFollowersTextResponseParams]) -> str: ...
    @overload
    async def followers(self, **params: Unpack[BlueskyFollowersDefaultParams]) -> BlueskyFollowersResponse: ...
    @overload
    async def follows(self, **params: Unpack[BlueskyFollowsStreamParams]) -> BinaryIO: ...
    @overload
    async def follows(self, **params: Unpack[BlueskyFollowsTextResponseParams]) -> str: ...
    @overload
    async def follows(self, **params: Unpack[BlueskyFollowsDefaultParams]) -> BlueskyFollowsResponse: ...
    @overload
    async def post_likes(self, **params: Unpack[BlueskyPostLikesStreamParams]) -> BinaryIO: ...
    @overload
    async def post_likes(self, **params: Unpack[BlueskyPostLikesTextResponseParams]) -> str: ...
    @overload
    async def post_likes(self, **params: Unpack[BlueskyPostLikesDefaultParams]) -> BlueskyPostLikesResponse: ...
    @overload
    async def post_quotes(self, **params: Unpack[BlueskyPostQuotesStreamParams]) -> BinaryIO: ...
    @overload
    async def post_quotes(self, **params: Unpack[BlueskyPostQuotesTextResponseParams]) -> str: ...
    @overload
    async def post_quotes(self, **params: Unpack[BlueskyPostQuotesDefaultParams]) -> BlueskyPostQuotesResponse: ...
    @overload
    async def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByStreamParams]) -> BinaryIO: ...
    @overload
    async def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByTextResponseParams]) -> str: ...
    @overload
    async def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByDefaultParams]) -> BlueskyPostRepostedByResponse: ...
    @overload
    async def post_thread(self, **params: Unpack[BlueskyPostThreadStreamParams]) -> BinaryIO: ...
    @overload
    async def post_thread(self, **params: Unpack[BlueskyPostThreadTextResponseParams]) -> str: ...
    @overload
    async def post_thread(self, **params: Unpack[BlueskyPostThreadDefaultParams]) -> BlueskyPostThreadResponse: ...
    @overload
    async def posts(self, **params: Unpack[BlueskyPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def posts(self, **params: Unpack[BlueskyPostsTextResponseParams]) -> str: ...
    @overload
    async def posts(self, **params: Unpack[BlueskyPostsDefaultParams]) -> BlueskyPostsResponse: ...
    @overload
    async def profile(self, **params: Unpack[BlueskyProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[BlueskyProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[BlueskyProfileDefaultParams]) -> BlueskyProfileResponse: ...
    @overload
    async def search_actors(self, **params: Unpack[BlueskySearchActorsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_actors(self, **params: Unpack[BlueskySearchActorsTextResponseParams]) -> str: ...
    @overload
    async def search_actors(self, **params: Unpack[BlueskySearchActorsDefaultParams]) -> BlueskySearchActorsResponse: ...
    @overload
    async def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsTextResponseParams]) -> str: ...
    @overload
    async def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsDefaultParams]) -> BlueskyTrendingTopicsResponse: ...

class _AsyncBlueskyGroup:
    @overload
    async def author_feed(self, **params: Unpack[BlueskyAuthorFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def author_feed(self, **params: Unpack[BlueskyAuthorFeedTextResponseParams]) -> str: ...
    @overload
    async def author_feed(self, **params: Unpack[BlueskyAuthorFeedDefaultParams]) -> BlueskyAuthorFeedResponse: ...
    @overload
    async def followers(self, **params: Unpack[BlueskyFollowersStreamParams]) -> BinaryIO: ...
    @overload
    async def followers(self, **params: Unpack[BlueskyFollowersTextResponseParams]) -> str: ...
    @overload
    async def followers(self, **params: Unpack[BlueskyFollowersDefaultParams]) -> BlueskyFollowersResponse: ...
    @overload
    async def follows(self, **params: Unpack[BlueskyFollowsStreamParams]) -> BinaryIO: ...
    @overload
    async def follows(self, **params: Unpack[BlueskyFollowsTextResponseParams]) -> str: ...
    @overload
    async def follows(self, **params: Unpack[BlueskyFollowsDefaultParams]) -> BlueskyFollowsResponse: ...
    @overload
    async def post_likes(self, **params: Unpack[BlueskyPostLikesStreamParams]) -> BinaryIO: ...
    @overload
    async def post_likes(self, **params: Unpack[BlueskyPostLikesTextResponseParams]) -> str: ...
    @overload
    async def post_likes(self, **params: Unpack[BlueskyPostLikesDefaultParams]) -> BlueskyPostLikesResponse: ...
    @overload
    async def post_quotes(self, **params: Unpack[BlueskyPostQuotesStreamParams]) -> BinaryIO: ...
    @overload
    async def post_quotes(self, **params: Unpack[BlueskyPostQuotesTextResponseParams]) -> str: ...
    @overload
    async def post_quotes(self, **params: Unpack[BlueskyPostQuotesDefaultParams]) -> BlueskyPostQuotesResponse: ...
    @overload
    async def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByStreamParams]) -> BinaryIO: ...
    @overload
    async def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByTextResponseParams]) -> str: ...
    @overload
    async def post_reposted_by(self, **params: Unpack[BlueskyPostRepostedByDefaultParams]) -> BlueskyPostRepostedByResponse: ...
    @overload
    async def post_thread(self, **params: Unpack[BlueskyPostThreadStreamParams]) -> BinaryIO: ...
    @overload
    async def post_thread(self, **params: Unpack[BlueskyPostThreadTextResponseParams]) -> str: ...
    @overload
    async def post_thread(self, **params: Unpack[BlueskyPostThreadDefaultParams]) -> BlueskyPostThreadResponse: ...
    @overload
    async def posts(self, **params: Unpack[BlueskyPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def posts(self, **params: Unpack[BlueskyPostsTextResponseParams]) -> str: ...
    @overload
    async def posts(self, **params: Unpack[BlueskyPostsDefaultParams]) -> BlueskyPostsResponse: ...
    @overload
    async def profile(self, **params: Unpack[BlueskyProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[BlueskyProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[BlueskyProfileDefaultParams]) -> BlueskyProfileResponse: ...
    @overload
    async def search_actors(self, **params: Unpack[BlueskySearchActorsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_actors(self, **params: Unpack[BlueskySearchActorsTextResponseParams]) -> str: ...
    @overload
    async def search_actors(self, **params: Unpack[BlueskySearchActorsDefaultParams]) -> BlueskySearchActorsResponse: ...
    @overload
    async def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsTextResponseParams]) -> str: ...
    @overload
    async def trending_topics(self, **params: Unpack[BlueskyTrendingTopicsDefaultParams]) -> BlueskyTrendingTopicsResponse: ...

BlueskyAuthorFeedDefaultParams = TypedDict('BlueskyAuthorFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyAuthorFeedTextResponseParams = TypedDict('BlueskyAuthorFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyAuthorFeedStreamParams = TypedDict('BlueskyAuthorFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyFollowersDefaultParams = TypedDict('BlueskyFollowersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyFollowersTextResponseParams = TypedDict('BlueskyFollowersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyFollowersStreamParams = TypedDict('BlueskyFollowersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyFollowsDefaultParams = TypedDict('BlueskyFollowsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyFollowsTextResponseParams = TypedDict('BlueskyFollowsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyFollowsStreamParams = TypedDict('BlueskyFollowsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'actor': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostLikesDefaultParams = TypedDict('BlueskyPostLikesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostLikesTextResponseParams = TypedDict('BlueskyPostLikesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostLikesStreamParams = TypedDict('BlueskyPostLikesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostQuotesDefaultParams = TypedDict('BlueskyPostQuotesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostQuotesTextResponseParams = TypedDict('BlueskyPostQuotesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostQuotesStreamParams = TypedDict('BlueskyPostQuotesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostRepostedByDefaultParams = TypedDict('BlueskyPostRepostedByDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostRepostedByTextResponseParams = TypedDict('BlueskyPostRepostedByTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostRepostedByStreamParams = TypedDict('BlueskyPostRepostedByStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'uri': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyPostThreadDefaultParams = TypedDict('BlueskyPostThreadDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'uri': Required[str],
    'depth': NotRequired[int],
}, total=False)

BlueskyPostThreadTextResponseParams = TypedDict('BlueskyPostThreadTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'uri': Required[str],
    'depth': NotRequired[int],
}, total=False)

BlueskyPostThreadStreamParams = TypedDict('BlueskyPostThreadStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'uri': Required[str],
    'depth': NotRequired[int],
}, total=False)

BlueskyPostsDefaultParams = TypedDict('BlueskyPostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'uris': Required[list[str]],
}, total=False)

BlueskyPostsTextResponseParams = TypedDict('BlueskyPostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'uris': Required[list[str]],
}, total=False)

BlueskyPostsStreamParams = TypedDict('BlueskyPostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'uris': Required[list[str]],
}, total=False)

BlueskyProfileDefaultParams = TypedDict('BlueskyProfileDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'actor': Required[str],
}, total=False)

BlueskyProfileTextResponseParams = TypedDict('BlueskyProfileTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'actor': Required[str],
}, total=False)

BlueskyProfileStreamParams = TypedDict('BlueskyProfileStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'actor': Required[str],
}, total=False)

BlueskySearchActorsDefaultParams = TypedDict('BlueskySearchActorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskySearchActorsTextResponseParams = TypedDict('BlueskySearchActorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskySearchActorsStreamParams = TypedDict('BlueskySearchActorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

BlueskyTrendingTopicsDefaultParams = TypedDict('BlueskyTrendingTopicsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

BlueskyTrendingTopicsTextResponseParams = TypedDict('BlueskyTrendingTopicsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

BlueskyTrendingTopicsStreamParams = TypedDict('BlueskyTrendingTopicsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
