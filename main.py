from feedback_agent import ReviewAgent
from trend_engine import TrendEngine
from datetime import datetime

if __name__ == "__main__":
    app_url = input("Enter Google Play app URL: ").strip()

    while True:
        target_date = input("Enter target date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(target_date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format! Please enter in YYYY-MM-DD format (e.g., 2024-06-30).")

    agent = ReviewAgent(app_url)
    daily_topics = agent.process_daily_reviews(target_date)

    engine = TrendEngine()
    report = engine.build_trend_table(daily_topics)

    print(report)
