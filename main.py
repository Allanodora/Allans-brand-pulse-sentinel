import logging
from src.agent_core import BrandSentinelAgent
from src.storage import SentinelDB

logging.basicConfig(level=logging.INFO, format='ALLAN_AUTOMATED_SENTINEL - %(levelname)s - %(message)s')

def main():
    db = SentinelDB()
    # TESTING REAL-WORLD COMPETITOR: Tesla
    agent = BrandSentinelAgent(brand_name="Tesla")
    
    print("\n" + "="*50)
    print("ALLAN_AUTOMATED LIVE TEST: TARGET = TESLA")
    print("="*50 + "\n")
    
    # Run 10 mentions
    mentions = agent.scraper.fetch_mentions("Tesla", limit=10)
    for m in mentions:
        pred = agent.classifier.predict(m.content)
        db.save_detection(m, pred)
        
        if pred['impact_level'] == "CRISIS":
            print(f"[!!!] PR CRISIS DETECTED for Tesla: {m.content[:60]}...")
    
    print("\n--- BRAND HEALTH REPORT ---")
    print(db.get_summary())

if __name__ == "__main__":
    main()
