import logging
from src.scraper import RedditScraper
from src.classifier import SentimentClassifier

# Setup 2026-style structured logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class BrandSentinelAgent:
    def __init__(self, brand_name: str):
        self.brand_name = brand_name
        self.scraper = RedditScraper(mode="mock")
        self.classifier = SentimentClassifier()
        
    def run_autonomous_cycle(self):
        logger.info(f"--- Starting Sentinel Cycle for: {self.brand_name} ---")
        
        # 1. Ingest
        mentions = self.scraper.fetch_mentions(self.brand_name)
        
        # 2. Analyze & Decide
        for mention in mentions:
            prediction = self.classifier.predict(mention.content)
            impact = prediction['impact_level']
            conf = prediction['confidence']
            
            # Agent Decision Logic
            if impact == "CRISIS" and conf > 0.8:
                self._trigger_alert(mention, prediction)
            elif impact == "ADVOCACY":
                self._log_marketing_opportunity(mention)
            else:
                logger.info(f"Neutral mention ignored from user: {mention.author}")

    def _trigger_alert(self, mention, prediction):
        """Simulates an autonomous alert to Slack/Email."""
        print(f"\n[!!!] AGENT ALERT: High-Priority Crisis Detected!")
        print(f"Post by {mention.author}: '{mention.content[:100]}...'")
        print(f"Action: Notifying PR Team immediately. Confidence: {prediction['confidence']}\n")

    def _log_marketing_opportunity(self, mention):
        """Simulates logging a positive brand mention for marketing."""
        print(f"\n[+] AGENT UPDATE: Brand Advocate Found!")
        print(f"Post by {mention.author}: '{mention.content[:100]}...'")
        print(f"Action: Added to Weekly Positive Sentiment Report.\n")

if __name__ == "__main__":
    agent = BrandSentinelAgent(brand_name="Apple")
    agent.run_autonomous_cycle()
