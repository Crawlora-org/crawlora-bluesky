# Bluesky API endpoint reference and client usage

This reference lists all 11 public Bluesky API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/bluesky`, `crawlora-bluesky`, and `crawlora-bluesky` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Bluesky locally; Crawlora is independent from and not endorsed by Bluesky or its owners.

The package tracks the public API contract revision `sha256:bae1df4ad0adad125f014be101c10df9d3efdeb80d21c86b2a27ba0687911102` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `bluesky`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `authorFeed` | `author_feed` | `bluesky.author_feed` | `GET /bluesky/author-feed` | `actor` (query, required), `limit` (query, optional), `cursor` (query, optional) | A Bluesky account's posts |
| `followers` | `followers` | `bluesky.followers` | `GET /bluesky/followers` | `actor` (query, required), `limit` (query, optional), `cursor` (query, optional) | A Bluesky account's followers |
| `follows` | `follows` | `bluesky.follows` | `GET /bluesky/follows` | `actor` (query, required), `limit` (query, optional), `cursor` (query, optional) | Accounts a Bluesky account follows |
| `postLikes` | `post_likes` | `bluesky.post_likes` | `GET /bluesky/post-likes` | `uri` (query, required), `limit` (query, optional), `cursor` (query, optional) | List actors who liked a Bluesky post |
| `postQuotes` | `post_quotes` | `bluesky.post_quotes` | `GET /bluesky/post-quotes` | `uri` (query, required), `limit` (query, optional), `cursor` (query, optional) | List quotes of a Bluesky post |
| `postRepostedBy` | `post_reposted_by` | `bluesky.post_reposted_by` | `GET /bluesky/post-reposted-by` | `uri` (query, required), `limit` (query, optional), `cursor` (query, optional) | List actors who reposted a Bluesky post |
| `posts` | `posts` | `bluesky.posts` | `GET /bluesky/posts` | `uris` (query, required) | Look up Bluesky posts in a batch |
| `postThread` | `post_thread` | `bluesky.post_thread` | `GET /bluesky/post-thread` | `uri` (query, required), `depth` (query, optional) | A Bluesky post and its reply tree |
| `profile` | `profile` | `bluesky.profile` | `GET /bluesky/profile` | `actor` (query, required) | A Bluesky account's full public profile |
| `searchActors` | `search_actors` | `bluesky.search_actors` | `GET /bluesky/search-actors` | `q` (query, required), `limit` (query, optional), `cursor` (query, optional) | Search Bluesky accounts |
| `trendingTopics` | `trending_topics` | `bluesky.trending_topics` | `GET /bluesky/trending-topics` | — | Bluesky's current trending topics |

## Client forms

- JavaScript: import `BlueskyClient` (also exported as `Client`) from `@crawlora-org/bluesky`; use `new BlueskyClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `BlueskyClient` (also exported as `Client`) from `crawlora_bluesky`; use `with BlueskyClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncBlueskyClient`, used with `async with` and `await`.
- Rust: add `crawlora-bluesky` with Cargo; import `Client` and the generated operation parameter struct, then call `client.bluesky.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
