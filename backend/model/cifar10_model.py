import torch
import torch.nn as nn
import torch.nn.functional as F
from torchvision import transforms
from PIL import Image
import numpy as np

class CIFAR10Net(nn.Module):
    def __init__(self):
        super(CIFAR10Net, self).__init__()
        self.conv1 = nn.Conv2d(3, 32, 3, padding=1)
        self.conv2 = nn.Conv2d(32, 64, 3, padding=1)
        self.conv3 = nn.Conv2d(64, 64, 3, padding=1)
        self.pool = nn.MaxPool2d(2, 2)
        self.fc1 = nn.Linear(64 * 4 * 4, 512)
        self.fc2 = nn.Linear(512, 10)
        self.dropout = nn.Dropout(0.2)

    def forward(self, x):
        x = self.pool(F.relu(self.conv1(x)))
        x = self.pool(F.relu(self.conv2(x)))
        x = self.pool(F.relu(self.conv3(x)))
        x = x.view(-1, 64 * 4 * 4)
        x = F.relu(self.fc1(x))
        x = self.dropout(x)
        x = self.fc2(x)
        return x

class CIFAR10Classifier:
    def __init__(self):
        self.device = torch.device('cpu')
        self.model = CIFAR10Net()
        self.labels = [
            'airplane', 'automobile', 'bird', 'cat', 'deer',
            'dog', 'frog', 'horse', 'ship', 'truck'
        ]
        self.transform = transforms.Compose([
            transforms.Resize((32, 32)),
            transforms.ToTensor(),
            transforms.Normalize((0.4914, 0.4822, 0.4465), (0.2023, 0.1994, 0.2010))
        ])
        self._create_dummy_model()

    def _create_dummy_model(self):
        """デモ用の簡易モデルを作成（本来は事前学習済みモデルを読み込み）"""
        self.model.eval()
        torch.manual_seed(42)
        for param in self.model.parameters():
            param.data.normal_(0, 0.02)

    def predict(self, image: Image.Image):
        if image.mode != 'RGB':
            image = image.convert('RGB')

        image_tensor = self.transform(image).unsqueeze(0)

        with torch.no_grad():
            outputs = self.model(image_tensor)
            probabilities = F.softmax(outputs, dim=1)
            scores = probabilities.cpu().numpy()[0]

        predictions = []
        for i, score in enumerate(scores):
            predictions.append({
                "label": self.labels[i],
                "score": float(score)
            })

        predictions.sort(key=lambda x: x["score"], reverse=True)

        return {
            "label": predictions[0]["label"],
            "score": predictions[0]["score"],
            "all_predictions": predictions[:5]
        }