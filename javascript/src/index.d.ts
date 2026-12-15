import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class BlueskyClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  authorFeed(params: OperationParamsMap["bluesky-author-feed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  followers(params: OperationParamsMap["bluesky-followers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  follows(params: OperationParamsMap["bluesky-follows"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  postLikes(params: OperationParamsMap["bluesky-post-likes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  postQuotes(params: OperationParamsMap["bluesky-post-quotes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  postRepostedBy(params: OperationParamsMap["bluesky-post-reposted-by"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  postThread(params: OperationParamsMap["bluesky-post-thread"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  posts(params: OperationParamsMap["bluesky-posts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  profile(params: OperationParamsMap["bluesky-profile"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchActors(params: OperationParamsMap["bluesky-search-actors"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trendingTopics(params?: OperationParamsMap["bluesky-trending-topics"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  authorFeed(params: OperationParamsMap["bluesky-author-feed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  followers(params: OperationParamsMap["bluesky-followers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  follows(params: OperationParamsMap["bluesky-follows"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  postLikes(params: OperationParamsMap["bluesky-post-likes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  postQuotes(params: OperationParamsMap["bluesky-post-quotes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  postRepostedBy(params: OperationParamsMap["bluesky-post-reposted-by"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  postThread(params: OperationParamsMap["bluesky-post-thread"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  posts(params: OperationParamsMap["bluesky-posts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  profile(params: OperationParamsMap["bluesky-profile"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchActors(params: OperationParamsMap["bluesky-search-actors"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trendingTopics(params?: OperationParamsMap["bluesky-trending-topics"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  authorFeed(...args: OperationRequestArgs<"bluesky-author-feed">): Promise<OperationResponseMap["bluesky-author-feed"]>;
  followers(...args: OperationRequestArgs<"bluesky-followers">): Promise<OperationResponseMap["bluesky-followers"]>;
  follows(...args: OperationRequestArgs<"bluesky-follows">): Promise<OperationResponseMap["bluesky-follows"]>;
  postLikes(...args: OperationRequestArgs<"bluesky-post-likes">): Promise<OperationResponseMap["bluesky-post-likes"]>;
  postQuotes(...args: OperationRequestArgs<"bluesky-post-quotes">): Promise<OperationResponseMap["bluesky-post-quotes"]>;
  postRepostedBy(...args: OperationRequestArgs<"bluesky-post-reposted-by">): Promise<OperationResponseMap["bluesky-post-reposted-by"]>;
  postThread(...args: OperationRequestArgs<"bluesky-post-thread">): Promise<OperationResponseMap["bluesky-post-thread"]>;
  posts(...args: OperationRequestArgs<"bluesky-posts">): Promise<OperationResponseMap["bluesky-posts"]>;
  profile(...args: OperationRequestArgs<"bluesky-profile">): Promise<OperationResponseMap["bluesky-profile"]>;
  searchActors(...args: OperationRequestArgs<"bluesky-search-actors">): Promise<OperationResponseMap["bluesky-search-actors"]>;
  trendingTopics(...args: OperationRequestArgs<"bluesky-trending-topics">): Promise<OperationResponseMap["bluesky-trending-topics"]>;
}
export { BlueskyClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default BlueskyClient;
