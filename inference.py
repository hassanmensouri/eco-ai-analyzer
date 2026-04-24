import torch
from PIL import Image
from pathlib import Path
from torchvision import transforms
import torch.nn as nn
import torchvision.models as models

# نفس architecture
class ResNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.network = models.resnet50(pretrained=False)
        num_ftrs = self.network.fc.in_features
        self.network.fc = nn.Linear(num_ftrs, 6)

    def forward(self, xb):
        return self.network(xb)

# load model
model = ResNet()
model.load_state_dict(torch.load("model.pth", map_location="cpu"))
model.eval()

classes = ['cardboard','glass','metal','paper','plastic','trash']

# transforms
transformations = transforms.Compose([
    transforms.Resize((224,224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485,0.456,0.406],[0.229,0.224,0.225])
])

# CO2 data
co2_factors = {
    "plastic": 6.0,
    "metal": 2.5,
    "glass": 1.5,
    "paper": 1.0,
    "cardboard": 0.8,
    "trash": 3.0
}

def predict(image_path):
    image = Image.open(Path(image_path)).convert('RGB')
    img_tensor = transformations(image).unsqueeze(0)

    with torch.no_grad():
        outputs = model(img_tensor)
        _, preds = torch.max(outputs, dim=1)

    return classes[preds[0]]

def impact_level(co2):
    if co2 < 1:
        return "Low"
    elif co2 < 3:
        return "Medium"
    else:
        return "High"

recommendations = {
    "plastic": "Use reusable glass or recycled plastic.",
    "metal": "Prefer recycled metal.",
    "glass": "Reuse glass multiple times.",
    "paper": "Choose recycled paper.",
    "cardboard": "Use recycled cardboard.",
    "trash": "Sort and recycle properly."
}

def analyze(image_path, weight):
    material = predict(image_path)
    co2 = weight * co2_factors[material]

    return {
        "material": material,
        "co2": round(co2, 2),
        "impact": impact_level(co2),
        "recommendation": recommendations[material]
    }
# test
print(analyze("1.jpg.png", 0.5))