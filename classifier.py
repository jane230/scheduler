from typing import List, Dict


class RootCauseClassifier:
    """
    Simple deterministic rules-based classifier.
    In production this could wrap an LLM or ML model,
    but business rules remain testable.
    """

    KEYWORDS = {
        "pricing": ["fee", "charge", "cost", "price"],
        "delay": ["late", "delay", "waiting", "slow"],
        "support": ["agent", "help", "service", "rude"],
        "technical": ["bug", "error", "crash", "broken"]
    }

    def classify(self, text: str) -> str:
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")

        text = text.lower()

        for label, words in self.KEYWORDS.items():
            if any(word in text for word in words):
                return label

        return "other"

    def batch_classify(self, complaints: List[str]) -> Dict[str, int]:
        results = {}

        for complaint in complaints:
            label = self.classify(complaint)
            results[label] = results.get(label, 0) + 1

        return results
