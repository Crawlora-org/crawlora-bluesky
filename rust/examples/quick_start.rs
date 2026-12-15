use crawlora_bluesky::{BlueskyProfileParams, Client, ModelBlueskyProfileResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .bluesky
        .profile(BlueskyProfileParams {
            actor: Some("bsky.app".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelBlueskyProfileResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
