import pandas as pd
from collections import Counter

class TrendEngine:
    def build_trend_table(self, daily_topics):
        rows = {}

        for date, topics in daily_topics.items():
            counts = Counter(topics)
            for topic, freq in counts.items():
                if topic not in rows:
                    rows[topic] = {}
                rows[topic][date] = freq

        df = pd.DataFrame(rows).fillna(0).T
        return df.sort_index(axis=1)
