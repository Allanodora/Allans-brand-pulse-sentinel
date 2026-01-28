import sqlite3
import pandas as pd
from datetime import datetime

class SentinelDB:
    def __init__(self, db_name="data/sentinel.db"):
        self.conn = sqlite3.connect(db_name)
        self._create_table()

    def _create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME,
            author TEXT,
            content TEXT,
            impact_level TEXT,
            confidence REAL
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def save_detection(self, mention, prediction):
        query = "INSERT INTO detections (timestamp, author, content, impact_level, confidence) VALUES (?, ?, ?, ?, ?)"
        self.conn.execute(query, (
            datetime.now(),
            mention.author,
            mention.content,
            prediction['impact_level'],
            prediction['confidence']
        ))
        self.conn.commit()

    def get_summary(self):
        return pd.read_sql("SELECT impact_level, COUNT(*) as count FROM detections GROUP BY impact_level", self.conn)
