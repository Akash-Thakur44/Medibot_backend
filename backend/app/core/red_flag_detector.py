# backend/app/core/red_flag_detector.py

RED_FLAGS = {
    "chest pain": "Possible cardiac emergency",
    "shortness of breath": "Possible respiratory distress",
    "loss of consciousness": "Neurological emergency",
    "severe bleeding": "Trauma emergency",
    "sudden vision loss": "Possible stroke"
}


class RedFlagDetector:
    def detect(self, symptoms: list) -> list:
        alerts = []

        for symptom in symptoms:
            if symptom in RED_FLAGS:
                alerts.append({
                    "symptom": symptom,
                    "reason": RED_FLAGS[symptom]
                })

        return alerts
