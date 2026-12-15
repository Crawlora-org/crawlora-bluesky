# Crawlora Bluesky API client for PHP (`crawlora/bluesky`)

This PHP package calls Crawlora's hosted Bluesky API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering public profiles, feeds, social graphs, post threads, and trending topics. It does not call or scrape Bluesky directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-php-pricing)

## Install

```sh
composer require crawlora/bluesky
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Bluesky\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("bluesky-profile", ['actor' => 'bsky.app']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 11 API operations.

## Supported Bluesky API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-bluesky). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/docs/usage.md).
