import os
from datetime import datetime
from src.preprocess import SocialMention, clean_text

class RedditScraper:
    def __init__(self, mode="mock"):
        self.mode = mode

    def fetch_mentions(self, keyword: str, limit: int = 5):
        if self.mode == "mock":
            return self._generate_mock_data(keyword, limit)
        # Real PRAW logic would go here later
        return []

    def _generate_mock_data(self, keyword: str, limit: int):
        mock_posts = [
            f"I love the new {keyword}! It is amazing and works perfectly.",
            f"{keyword} is okay, but it crashes sometimes on my laptop.",
            f"Absolutely hate the customer service for {keyword}. Totally broken.",
            f"Just bought some {keyword} stock. Hoping for the best!",
            f"Why is {keyword} so expensive? Not worth the money."
        ]
        mentions = []
        for i in range(min(limit, len(mock_posts))):
            mention = SocialMention(
                author=f"user_{i}",
                content=clean_text(mock_posts[i]),
                subreddit="technology",
                created_at=datetime.now(),
                url=f"https://reddit.com{i}"
            )
            mentions.append(mention)
        return mentions

if __name__ == "__main__":
    scraper = RedditScraper(mode="mock")
    print("--- Running in MOCK Mode (No API Keys Needed) ---")
    data = scraper.fetch_mentions("Apple", limit=5)
    for m in data:
        print(f"Verified Mention: {m.content[:50]}...")
