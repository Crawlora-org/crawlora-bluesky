<?php

declare(strict_types=1);

namespace Crawlora\Bluesky;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'bluesky';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 11;
    public const OPERATION_IDS = ["bluesky-author-feed", "bluesky-followers", "bluesky-follows", "bluesky-post-likes", "bluesky-post-quotes", "bluesky-post-reposted-by", "bluesky-post-thread", "bluesky-posts", "bluesky-profile", "bluesky-search-actors", "bluesky-trending-topics"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"bluesky-author-feed": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-author-feed", "method": "GET", "params": [{"description": "A handle (e.g. bsky.app) or DID", "in": "query", "name": "actor", "required": true, "type": "string", "x-example": "bsky.app"}, {"description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Pagination cursor from a previous response's cursor field", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/author-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "actor", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-followers": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-followers", "method": "GET", "params": [{"description": "A handle (e.g. bsky.app) or DID", "in": "query", "name": "actor", "required": true, "type": "string", "x-example": "bsky.app"}, {"description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Pagination cursor from a previous response's cursor field", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/followers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "actor", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-follows": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-follows", "method": "GET", "params": [{"description": "A handle (e.g. bsky.app) or DID", "in": "query", "name": "actor", "required": true, "type": "string", "x-example": "bsky.app"}, {"description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Pagination cursor from a previous response's cursor field", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/follows", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "actor", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-post-likes": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-post-likes", "method": "GET", "params": [{"description": "The post's at:// URI", "in": "query", "name": "uri", "required": true, "type": "string", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}, {"default": 25, "description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/post-likes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "uri", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-post-quotes": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-post-quotes", "method": "GET", "params": [{"description": "The quoted post's at:// URI", "in": "query", "name": "uri", "required": true, "type": "string", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}, {"default": 25, "description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/post-quotes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "uri", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-post-reposted-by": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-post-reposted-by", "method": "GET", "params": [{"description": "The post's at:// URI", "in": "query", "name": "uri", "required": true, "type": "string", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}, {"default": 25, "description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/post-reposted-by", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "uri", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-post-thread": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-post-thread", "method": "GET", "params": [{"description": "The post's at:// URI, e.g. from an author-feed or search-actors result's post uri field", "in": "query", "name": "uri", "required": true, "type": "string", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}, {"description": "Reply-tree depth, 1-10", "in": "query", "name": "depth", "type": "integer", "x-example": 6}], "path": "/bluesky/post-thread", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "uri", "required": true, "type": "string"}, {"in": "query", "name": "depth", "type": "integer"}], "security": ["ApiKeyAuth"]}, "bluesky-posts": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-posts", "method": "GET", "params": [{"collectionFormat": "csv", "description": "One or more at:// post URIs (1-25); repeat the parameter for multiple URIs", "in": "query", "items": {"type": "string"}, "name": "uris", "required": true, "type": "array", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}], "path": "/bluesky/posts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"collectionFormat": "csv", "in": "query", "name": "uris", "required": true, "type": "array"}], "security": ["ApiKeyAuth"]}, "bluesky-profile": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-profile", "method": "GET", "params": [{"description": "A handle (e.g. bsky.app) or DID (e.g. did:plc:z72i7hdynmk6r22z27h6tvur)", "in": "query", "name": "actor", "required": true, "type": "string", "x-example": "bsky.app"}], "path": "/bluesky/profile", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "actor", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-search-actors": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-search-actors", "method": "GET", "params": [{"description": "Search text", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "news"}, {"description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Pagination cursor from a previous response's cursor field", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/search-actors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-trending-topics": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-trending-topics", "method": "GET", "params": [], "path": "/bluesky/trending-topics", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-bluesky-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function author_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-author-feed", $params, $responseType);
    }
    public function followers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-followers", $params, $responseType);
    }
    public function follows(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-follows", $params, $responseType);
    }
    public function post_likes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-post-likes", $params, $responseType);
    }
    public function post_quotes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-post-quotes", $params, $responseType);
    }
    public function post_reposted_by(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-post-reposted-by", $params, $responseType);
    }
    public function post_thread(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-post-thread", $params, $responseType);
    }
    public function posts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-posts", $params, $responseType);
    }
    public function profile(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-profile", $params, $responseType);
    }
    public function search_actors(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-search-actors", $params, $responseType);
    }
    public function trending_topics(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("bluesky-trending-topics", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
