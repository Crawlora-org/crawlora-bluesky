# Crawlora Bluesky API client for Java

The official Java client for Crawlora's hosted Bluesky API. It exposes 11 endpoints covering public profiles, feeds, social graphs, post threads, and trending topics. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-bluesky</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-java-console) to get an API key.

```java
import net.crawlora.bluesky.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.profile(Map.ofEntries(Map.entry("actor", "bsky.app")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Bluesky API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-bluesky)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-java-api-docs)
