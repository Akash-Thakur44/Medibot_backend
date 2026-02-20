from PIL import Image
from app.vision.medclip_model import MedCLIPWrapper
from app.vision.image_labels import MEDICAL_IMAGE_LABELS


class MedCLIPImageAnalyzer:
    def __init__(self):
        self.model = MedCLIPWrapper()
        self.labels = MEDICAL_IMAGE_LABELS

    def analyze(self, image_path: str):
        image = Image.open(image_path).convert("RGB")

        probs = self.model.predict(image, self.labels)

        idx = probs.argmax()
        return {
            "top_match": self.labels[idx],
            "confidence": float(probs[idx])
        }
