import { BlueskyClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new BlueskyClient({ apiKey });

  const profile = await client.profile({ actor: "bsky.app" });
  console.log("profile", profile);
  const authorFeed = await client.authorFeed({ actor: "bsky.app", limit: 3 });
  console.log("authorFeed", authorFeed);
