# Crawlora Bluesky Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bluesky | `bluesky.author_feed` | `bluesky-author-feed` | `GET /bluesky/author-feed` | `actor` (query String required)<br>`limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `BlueskyAuthorFeedResponse` |  |
| bluesky | `bluesky.followers` | `bluesky-followers` | `GET /bluesky/followers` | `actor` (query String required)<br>`limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `BlueskyFollowersResponse` |  |
| bluesky | `bluesky.follows` | `bluesky-follows` | `GET /bluesky/follows` | `actor` (query String required)<br>`limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `BlueskyFollowsResponse` |  |
| bluesky | `bluesky.post_likes` | `bluesky-post-likes` | `GET /bluesky/post-likes` | `uri` (query String required)<br>`limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `BlueskyPostLikesResponse` |  |
| bluesky | `bluesky.post_quotes` | `bluesky-post-quotes` | `GET /bluesky/post-quotes` | `uri` (query String required)<br>`limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `BlueskyPostQuotesResponse` |  |
| bluesky | `bluesky.post_reposted_by` | `bluesky-post-reposted-by` | `GET /bluesky/post-reposted-by` | `uri` (query String required)<br>`limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `BlueskyPostRepostedByResponse` |  |
| bluesky | `bluesky.post_thread` | `bluesky-post-thread` | `GET /bluesky/post-thread` | `uri` (query String required)<br>`depth` (query i64) | `ApiKeyAuth` | `BlueskyPostThreadResponse` |  |
| bluesky | `bluesky.posts` | `bluesky-posts` | `GET /bluesky/posts` | `uris` (query Vec<String> required) | `ApiKeyAuth` | `BlueskyPostsResponse` |  |
| bluesky | `bluesky.profile` | `bluesky-profile` | `GET /bluesky/profile` | `actor` (query String required) | `ApiKeyAuth` | `BlueskyProfileResponse` |  |
| bluesky | `bluesky.search_actors` | `bluesky-search-actors` | `GET /bluesky/search-actors` | `q` (query String required)<br>`limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `BlueskySearchActorsResponse` |  |
| bluesky | `bluesky.trending_topics` | `bluesky-trending-topics` | `GET /bluesky/trending-topics` | none | `ApiKeyAuth` | `BlueskyTrendingTopicsResponse` |  |
