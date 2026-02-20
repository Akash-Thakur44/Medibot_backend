# backend/app/ai_modules/symptom_analyzer.py

import re
from typing import List, Dict

COMMON_SYMPTOMS = [
    "fever", "cough", "headache", "chest pain", "shortness of breath",
    "fatigue", "nausea", "vomiting", "diarrhea", "dizziness",
    "blurred vision", "weight loss", "weight gain", "palpitations"
]


class SymptomAnalyzer:
    def extract_symptoms(self, text: str) -> List[str]:
        text = text.lower()
        found = []

        for symptom in COMMON_SYMPTOMS:
            if symptom in text:
                found.append(symptom)

        return list(set(found))

    def analyze(self, text: str) -> Dict:
        symptoms = self.extract_symptoms(text)

        return {
            "raw_text": text,
            "symptoms": symptoms,
            "symptom_count": len(symptoms)
        }
