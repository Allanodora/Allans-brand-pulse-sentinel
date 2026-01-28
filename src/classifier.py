import torch
from transformers import pipeline
from typing import Dict

class SentimentClassifier:
    def __init__(self, model_name: str = "cardiffnlp/twitter-roberta-base-sentiment-latest"):
        """Initializes the RoBERTa sentiment pipeline."""
        print(f"Loading Model: {model_name}...")
        # Uses CPU for local development; can be switched to CUDA for GPU
        self.classifier = pipeline(
            "sentiment-analysis", 
            model=model_name, 
            tokenizer=model_name,
            device=-1
        )
        # Map model labels to business terms
        self.label_map = {
            "negative": "CRISIS",
            "neutral": "NEUTRAL",
            "positive": "ADVOCACY"
        }

    def predict(self, text: str) -> Dict:
        """Predicts sentiment and returns business-impact labels."""
        result = self.classifier(text)[0]
        label = result['label'].lower()
        score = result['score']
        
        return {
            "impact_level": self.label_map.get(label, "UNKNOWN"),
            "confidence": round(score, 4),
            "raw_text": text
        }

if __name__ == "__main__":
    model = SentimentClassifier()
    test_text = "This product is absolutely broken and the service is terrible."
    prediction = model.predict(test_text)
    print(f"\n--- Model Test Prediction ---")
    print(f"Text: {prediction['raw_text']}")
    print(f"Impact: {prediction['impact_level']} (Conf: {prediction['confidence']})")
