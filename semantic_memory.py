from difflib import SequenceMatcher

class TopicMemory:
    def __init__(self):
        self.known_topics = [
            "Delivery partner rude",
            "Food stale",
            "Maps not working properly",
            "Bring back 10 minute bolt delivery"
        ]

    def normalize_topic(self, text):
        best_match = None
        highest_score = 0

        for topic in self.known_topics:
            score = SequenceMatcher(None, text.lower(), topic.lower()).ratio()
            if score > highest_score:
                highest_score = score
                best_match = topic

        if highest_score < 0.6:
            self.known_topics.append(text)
            return text

        return best_match
