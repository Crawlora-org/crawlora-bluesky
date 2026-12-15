import { BlueskyClient } from "../src/index.js";

const client = new BlueskyClient({ apiKey: "test-key" });
void client.authorFeed({"actor": "sample"});
void client.request("bluesky-author-feed", {"actor": "sample"});
const streamResponse: Promise<Response> = client.request("bluesky-author-feed", {"actor": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("bluesky-author-feed", {"actor": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.authorFeed({"actor": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("bluesky-author-feed", {"actor": "sample", "limit": 1, "cursor": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("bluesky-author-feed", {"actor": "sample"}, { responseType: "text" });
void rawText;


void client.trendingTopics();
void client.request("bluesky-trending-topics");
// @ts-expect-error The selected operation requires its documented params.
void client.authorFeed();
