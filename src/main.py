#!/usr/bin/env python3
"""
LinkedIn Post Automation Orchestrator

Two modes:
1. Generate: User enters topics → generate content via Claude → save to database
2. Schedule: Sends one email daily at 10:00 AM Adelaide time with content from database
"""

import sys
import logging
import schedule
import time
import pytz

from .content_generator import ContentGenerator
from .database_helper import DatabaseHelper
from .send_email import SendEmail
from . import linkedin_formatter

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

ADELAIDE_TZ = pytz.timezone('Australia/Adelaide')


def get_topics_from_user() -> list[str]:
    """Prompt user for topics and return as a list."""
    print("\n" + "=" * 50)
    print("LinkedIn Post Automation - OrionX")
    print("=" * 50 + "\n")

    topics_input = input("Enter topics separated by commas: ")
    topics = [topic.strip() for topic in topics_input.split(',') if topic.strip()]

    if not topics:
        logger.error("No topics provided. Exiting.")
        sys.exit(1)

    logger.info(f"Received {len(topics)} topic(s): {topics}")
    return topics


def generate_and_save():
    """Get topics from user, generate content, and save to database."""
    topics = get_topics_from_user()

    generator = ContentGenerator()
    db = DatabaseHelper()

    db.save_topics(topics)
    logger.info("Topics saved to database")

    for topic in topics[:7]:
        logger.info(f"Generating content for: {topic}")

        try:
            content = generator.generate(topic)
            db.remove_topic(topic)
            db.save_content(topic, content)
            logger.info(f"Content saved for: {topic}")

        except Exception as e:
            logger.error(f"Error generating content for '{topic}': {e}")
            continue

    db.close()
    print("\n" + "=" * 50)
    print("All content generated and saved!")
    print("Run with --schedule to start the daily email scheduler.")
    print("=" * 50 + "\n")


def send_daily_email():
    """Send one email with the next available content from database."""
    db = DatabaseHelper()
    emailer = SendEmail()

    content_row = db.get_next_content()

    if content_row is None:
        logger.info("No content available to send.")
        db.close()
        return

    content_id, topic, content = content_row
    formatted_content = linkedin_formatter.format_linkedin_post(content)

    try:
        emailer.send_email(topic, formatted_content)
        logger.info(f"Email sent for: {topic}")
        db.remove_content_by_id(content_id)
        logger.info(f"Content removed from database after sending.")
    except Exception as e:
        logger.error(f"Error sending email for '{topic}': {e}")

    db.close()


def run_scheduler():
    """Run the scheduler to send emails at 10:00 AM Adelaide time daily."""
    print("\n" + "=" * 50)
    print("LinkedIn Post Scheduler - OrionX")
    print("Emails will be sent daily at 10:00 AM Adelaide time")
    print("=" * 50 + "\n")

    schedule.every().day.at("10:00", ADELAIDE_TZ).do(send_daily_email)

    logger.info("Scheduler started. Waiting for 10:00 AM Adelaide time...")

    while True:
        schedule.run_pending()
        time.sleep(60)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--schedule":
        run_scheduler()
    else:
        generate_and_save()


if __name__ == "__main__":
    main()
