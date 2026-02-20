# backend/app/ai_modules/image_recognition.py

from app.vision.inference_engine import VisionInferenceEngine


class ImageRecognition:
    def __init__(self):
        self.engine = VisionInferenceEngine()

    def analyze(self, image_path: str):
        vision_result = self.engine.analyze(image_path)

        severity = "LOW"
        if vision_result["category"] in ["wound", "inflammation"]:
            severity = "MEDIUM"
        if vision_result["confidence"] > 0.85:
            severity = "HIGH"

        return {
            "visual_finding": vision_result["category"],
            "vision_confidence": vision_result["confidence"],
            "estimated_severity": severity,
            "note": "Image analysis is assistive, not diagnostic."
        }
