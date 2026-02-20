# backend/app/core/risk_engine.py

class RiskEngine:
    def calculate_risk(self, symptom_count: int, red_flags: list) -> str:
        if red_flags:
            return "HIGH"

        if symptom_count >= 3:
            return "MEDIUM"

        return "LOW"
