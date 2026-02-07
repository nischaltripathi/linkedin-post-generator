import os
from pathlib import Path
from dotenv import load_dotenv
import psycopg2

load_dotenv(Path(__file__).parent / ".env")


class DatabaseHelper:
    def __init__(self):
        self.conn = psycopg2.connect(
            host="localhost",
            port=5432,
            database="linkedin_automation",
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

    def save_topics(self, topics):
        """Save topics to the database."""
        cursor = self.conn.cursor()
        for topic in topics:
            cursor.execute("INSERT INTO topics (topic) VALUES (%s)", (topic,))
        self.conn.commit()
        cursor.close()
        
    def get_all_topics(self):
        """Retrieve all topics from the database."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, topic, created_at FROM topics")
        results = cursor.fetchall()
        cursor.close()
        return results
    
    def remove_topic(self, topic):
        """Delete topic from database"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM topics WHERE topic = %s", (topic,))
        self.conn.commit()
        cursor.close()
    
    def save_content(self, topic, content):
        """Save content in database"""
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO topic_content (topic, content) VALUES (%s, %s)", (topic, content))
        self.conn.commit()
        cursor.close()
        
    def remove_content(self, topic):
        """Remove content from database by topic"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM topic_content WHERE topic = %s", (topic,))
        self.conn.commit()
        cursor.close()

    def get_next_content(self):
        """Get the oldest content entry from database."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, topic, content FROM topic_content ORDER BY created_at ASC LIMIT 1")
        result = cursor.fetchone()
        cursor.close()
        return result

    def remove_content_by_id(self, content_id):
        """Remove content from database by id"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM topic_content WHERE id = %s", (content_id,))
        self.conn.commit()
        cursor.close()

    def close(self):
        """Close the database connection."""
        self.conn.close()