# backend/app/core/report_generator.py

class ReportGenerator:
    def generate(
        self,
        symptoms: list,
        risk_level: str,
        red_flags: list,
        medical_answer: str,
        confidence: float
    ):
        return {
            "summary": medical_answer,
            "symptoms_detected": symptoms,
            "risk_level": risk_level,
            "red_flags": red_flags,
            "confidence_score": confidence,
            "disclaimer": (
                "This is not a medical diagnosis. "
                "Please consult a licensed medical professional."
            )
        }
