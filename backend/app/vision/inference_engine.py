# backend/app/vision/inference_engine.py

import torch
from app.vision.cnn_model import MedicalVisionModel
from app.vision.image_preprocessor import ImagePreprocessor


LABELS = ["normal", "skin_condition", "wound", "inflammation"]


class VisionInferenceEngine:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = MedicalVisionModel()
        self.model.to(self.device)
        self.model.eval()
        self.preprocessor = ImagePreprocessor()

    def analyze(self, image_path: str):
        image_tensor = self.preprocessor.preprocess(image_path).to(self.device)

        with torch.no_grad():
            logits = self.model(image_tensor)
            probs = torch.softmax(logits, dim=1)

        confidence, idx = torch.max(probs, dim=1)

        return {
            "category": LABELS[idx.item()],
            "confidence": round(confidence.item(), 2)
        }
