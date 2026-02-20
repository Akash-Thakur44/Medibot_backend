# backend/app/vision/cnn_model.py

import torch.nn as nn
from torchvision.models import resnet18


class MedicalVisionModel(nn.Module):
    def __init__(self, num_classes=4):
        super().__init__()
        self.model = resnet18(weights="IMAGENET1K_V1")
        self.model.fc = nn.Linear(self.model.fc.in_features, num_classes)

    def forward(self, x):
        return self.model(x)
