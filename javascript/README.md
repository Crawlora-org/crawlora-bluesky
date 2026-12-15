# @crawlora-org/bluesky — Bluesky API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Bluesky API.
It exposes 11 API endpoints for public profiles, feeds, social graphs, post threads, and trending topics through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-javascript-homepage). It does not run a browser or scrape Bluesky locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Bluesky or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-javascript-pricing)

## Install

```sh
npm install @crawlora-org/bluesky
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { BlueskyClient } from "@crawlora-org/bluesky";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new BlueskyClient({ apiKey });
const result1 = await client.profile({ actor: "bsky.app" });
console.log(result1);
const result2 = await client.authorFeed({ actor: "bsky.app", limit: 3 });
console.log(result2);
```

The client also exports `Client` as an alias for `BlueskyClient`. Operation
methods are available directly in camelCase and through the `bluesky`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Bluesky API endpoints

This package exposes each route below as a direct method and through the `bluesky` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-bluesky/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
