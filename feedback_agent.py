from datetime import datetime, timedelta
from semantic_memory import TopicMemory

class ReviewAgent:
    def __init__(self, app_url):
        self.app_url = app_url
        self.memory = TopicMemory()

    def process_daily_reviews(self, target_date):
        """
        Simulates daily batch ingestion of reviews.
        Replace this with Play Store scraping / API logic.
        """
        topics_by_date = {}
        target = datetime.strptime(target_date, "%Y-%m-%d")

        for i in range(30):
            date = (target - timedelta(days=i)).strftime("%Y-%m-%d")

            reviews = self._mock_reviews(date)
            topics = self._extract_topics(reviews)

            topics_by_date[date] = topics

        return topics_by_date

    def _extract_topics(self, reviews):
        topics = []
        for review in reviews:
            canonical = self.memory.normalize_topic(review)
            topics.append(canonical)
        return topics

    def _mock_reviews(self, date):
        return [
            "Delivery guy was rude",
            "Food was stale",
            "Maps not working properly",
            "Bring back 10 minute delivery",
            "Delivery partner behaved badly"
        ]
