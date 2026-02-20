# backend/app/ai_modules/confidence_scoring.py

class ConfidenceScorer:
    def score(self, symptom_count: int, rag_used: bool) -> float:
        base = 0.4

        if symptom_count > 0:
            base += 0.2

        if rag_used:
            base += 0.3

        return round(min(base, 0.95), 2)
