from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
import re

class SocialMention(BaseModel):
    """Schema for validated social media mentions."""
    platform: str = "reddit"
    author: str
    content: str = Field(..., min_length=5)
    subreddit: str
    created_at: datetime
    url: Optional[str] = None

def clean_text(text: str) -> str:
    """Standardizes text for NLP processing."""
    # Remove URLs, special characters, and lower case everything
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text.strip().lower()
