from .database_helper import DatabaseHelper

class GetPostTopics:
    """Take topic inputs from users."""
    def take_input(self):
        """Get topics from user and save to database."""
        topics = input("Please provide topics separated by commas: ").split(',')
        topics = [topic.strip() for topic in topics]
        database_helper = DatabaseHelper()
        database_helper.save_topics(topics)
        print(f"Saved {len(topics)} topics: {topics}")
        return topics

if __name__ == '__main__':
    get_topics = GetPostTopics()
    get_topics.take_input()

    # Show all saved topics
    print("\nAll saved topics:")
    for topic in get_topics.get_all_topics():
        print(f"  {topic[0]}: {topic[1]} (added {topic[2]})")

    get_topics.close()