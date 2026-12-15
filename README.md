# Bluesky clients for Crawlora

Official Crawlora client packages for the hosted Bluesky API. Access 11 API endpoints covering public profiles, feeds, social graphs, post threads, and trending topics from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Bluesky locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Bluesky or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/bluesky`](javascript/README.md)
- Python: [`crawlora-bluesky`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-bluesky`](go.mod)
- Ruby: [`crawlora-bluesky`](ruby/README.md)
- Java: [`net.crawlora:crawlora-bluesky:0.1.0`](java/README.md)
- PHP: [`crawlora/bluesky`](php/README.md)
- Rust: [`crawlora-bluesky`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 11 selected public Bluesky API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
