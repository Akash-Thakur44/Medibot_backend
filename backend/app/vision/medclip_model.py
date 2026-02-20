import torch
from medclip import MedCLIPModel, MedCLIPProcessor


class MedCLIPWrapper:
    def __init__(self, device=None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")

        self.model = MedCLIPModel.from_pretrained(self)
        self.model.to(self.device)
        self.model.eval()

        self.processor = MedCLIPProcessor()

    @torch.no_grad()
    def predict(self, image, texts):
        inputs = self.processor(
            images=image,
            text=texts,
            return_tensors="pt",
            padding=True
        )

        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        outputs = self.model(**inputs)

        logits = outputs.logits_per_image[0]
        probs = logits.softmax(dim=0)

        return probs.cpu().numpy()
