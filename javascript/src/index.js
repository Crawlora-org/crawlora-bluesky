import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class BlueskyClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-bluesky-js/0.1.0" });
    this["authorFeed"] = (...args) => this.request("bluesky-author-feed", ...args);
    this["followers"] = (...args) => this.request("bluesky-followers", ...args);
    this["follows"] = (...args) => this.request("bluesky-follows", ...args);
    this["postLikes"] = (...args) => this.request("bluesky-post-likes", ...args);
    this["postQuotes"] = (...args) => this.request("bluesky-post-quotes", ...args);
    this["postRepostedBy"] = (...args) => this.request("bluesky-post-reposted-by", ...args);
    this["postThread"] = (...args) => this.request("bluesky-post-thread", ...args);
    this["posts"] = (...args) => this.request("bluesky-posts", ...args);
    this["profile"] = (...args) => this.request("bluesky-profile", ...args);
    this["searchActors"] = (...args) => this.request("bluesky-search-actors", ...args);
    this["trendingTopics"] = (...args) => this.request("bluesky-trending-topics", ...args);
  }
}

export { BlueskyClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default BlueskyClient;
