require_relative "lib/crawlora/bluesky/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-bluesky"
  spec.version = Crawlora::Bluesky::VERSION
  spec.summary = "Bluesky API client for Crawlora (11 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Bluesky API. Access public profiles, feeds, social graphs, post threads, and trending topics. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=bluesky-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-bluesky", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-bluesky/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
