# Crawlora Bluesky JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bluesky | `bluesky.authorFeed` | `bluesky-author-feed` | `GET /bluesky/author-feed` | `actor` (query string required)<br>`limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `BlueskyAuthorFeedResponse` |  |
| bluesky | `bluesky.followers` | `bluesky-followers` | `GET /bluesky/followers` | `actor` (query string required)<br>`limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `BlueskyFollowersResponse` |  |
| bluesky | `bluesky.follows` | `bluesky-follows` | `GET /bluesky/follows` | `actor` (query string required)<br>`limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `BlueskyFollowsResponse` |  |
| bluesky | `bluesky.postLikes` | `bluesky-post-likes` | `GET /bluesky/post-likes` | `uri` (query string required)<br>`limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `BlueskyPostLikesResponse` |  |
| bluesky | `bluesky.postQuotes` | `bluesky-post-quotes` | `GET /bluesky/post-quotes` | `uri` (query string required)<br>`limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `BlueskyPostQuotesResponse` |  |
| bluesky | `bluesky.postRepostedBy` | `bluesky-post-reposted-by` | `GET /bluesky/post-reposted-by` | `uri` (query string required)<br>`limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `BlueskyPostRepostedByResponse` |  |
| bluesky | `bluesky.postThread` | `bluesky-post-thread` | `GET /bluesky/post-thread` | `uri` (query string required)<br>`depth` (query number) | `ApiKeyAuth` | `BlueskyPostThreadResponse` |  |
| bluesky | `bluesky.posts` | `bluesky-posts` | `GET /bluesky/posts` | `uris` (query Array<string> required) | `ApiKeyAuth` | `BlueskyPostsResponse` |  |
| bluesky | `bluesky.profile` | `bluesky-profile` | `GET /bluesky/profile` | `actor` (query string required) | `ApiKeyAuth` | `BlueskyProfileResponse` |  |
| bluesky | `bluesky.searchActors` | `bluesky-search-actors` | `GET /bluesky/search-actors` | `q` (query string required)<br>`limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `BlueskySearchActorsResponse` |  |
| bluesky | `bluesky.trendingTopics` | `bluesky-trending-topics` | `GET /bluesky/trending-topics` | none | `ApiKeyAuth` | `BlueskyTrendingTopicsResponse` |  |
