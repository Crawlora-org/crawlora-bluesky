require "json"
require "net/http"
require "uri"

module Crawlora
  module Bluesky
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"bluesky-author-feed": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-author-feed", "method": "GET", "params": [{"description": "A handle (e.g. bsky.app) or DID", "in": "query", "name": "actor", "required": true, "type": "string", "x-example": "bsky.app"}, {"description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Pagination cursor from a previous response's cursor field", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/author-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "actor", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-followers": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-followers", "method": "GET", "params": [{"description": "A handle (e.g. bsky.app) or DID", "in": "query", "name": "actor", "required": true, "type": "string", "x-example": "bsky.app"}, {"description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Pagination cursor from a previous response's cursor field", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/followers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "actor", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-follows": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-follows", "method": "GET", "params": [{"description": "A handle (e.g. bsky.app) or DID", "in": "query", "name": "actor", "required": true, "type": "string", "x-example": "bsky.app"}, {"description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Pagination cursor from a previous response's cursor field", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/follows", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "actor", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-post-likes": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-post-likes", "method": "GET", "params": [{"description": "The post's at:// URI", "in": "query", "name": "uri", "required": true, "type": "string", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}, {"default": 25, "description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/post-likes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "uri", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-post-quotes": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-post-quotes", "method": "GET", "params": [{"description": "The quoted post's at:// URI", "in": "query", "name": "uri", "required": true, "type": "string", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}, {"default": 25, "description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/post-quotes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "uri", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-post-reposted-by": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-post-reposted-by", "method": "GET", "params": [{"description": "The post's at:// URI", "in": "query", "name": "uri", "required": true, "type": "string", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}, {"default": 25, "description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/post-reposted-by", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "uri", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-post-thread": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-post-thread", "method": "GET", "params": [{"description": "The post's at:// URI, e.g. from an author-feed or search-actors result's post uri field", "in": "query", "name": "uri", "required": true, "type": "string", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}, {"description": "Reply-tree depth, 1-10", "in": "query", "name": "depth", "type": "integer", "x-example": 6}], "path": "/bluesky/post-thread", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "uri", "required": true, "type": "string"}, {"in": "query", "name": "depth", "type": "integer"}], "security": ["ApiKeyAuth"]}, "bluesky-posts": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-posts", "method": "GET", "params": [{"collectionFormat": "csv", "description": "One or more at:// post URIs (1-25); repeat the parameter for multiple URIs", "in": "query", "items": {"type": "string"}, "name": "uris", "required": true, "type": "array", "x-example": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"}], "path": "/bluesky/posts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"collectionFormat": "csv", "in": "query", "name": "uris", "required": true, "type": "array"}], "security": ["ApiKeyAuth"]}, "bluesky-profile": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-profile", "method": "GET", "params": [{"description": "A handle (e.g. bsky.app) or DID (e.g. did:plc:z72i7hdynmk6r22z27h6tvur)", "in": "query", "name": "actor", "required": true, "type": "string", "x-example": "bsky.app"}], "path": "/bluesky/profile", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "actor", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-search-actors": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-search-actors", "method": "GET", "params": [{"description": "Search text", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "news"}, {"description": "Page size, 1-100", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Pagination cursor from a previous response's cursor field", "in": "query", "name": "cursor", "type": "string"}], "path": "/bluesky/search-actors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "bluesky-trending-topics": {"bodyParam": null, "bodyRequired": false, "id": "bluesky-trending-topics", "method": "GET", "params": [], "path": "/bluesky/trending-topics", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["bluesky-author-feed", "bluesky-followers", "bluesky-follows", "bluesky-post-likes", "bluesky-post-quotes", "bluesky-post-reposted-by", "bluesky-post-thread", "bluesky-posts", "bluesky-profile", "bluesky-search-actors", "bluesky-trending-topics"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-bluesky-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('author_feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-author-feed', params, response_type: response_type)
      end
      define_method('followers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-followers', params, response_type: response_type)
      end
      define_method('follows') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-follows', params, response_type: response_type)
      end
      define_method('post_likes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-post-likes', params, response_type: response_type)
      end
      define_method('post_quotes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-post-quotes', params, response_type: response_type)
      end
      define_method('post_reposted_by') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-post-reposted-by', params, response_type: response_type)
      end
      define_method('post_thread') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-post-thread', params, response_type: response_type)
      end
      define_method('posts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-posts', params, response_type: response_type)
      end
      define_method('profile') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-profile', params, response_type: response_type)
      end
      define_method('search_actors') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-search-actors', params, response_type: response_type)
      end
      define_method('trending_topics') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('bluesky-trending-topics', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
