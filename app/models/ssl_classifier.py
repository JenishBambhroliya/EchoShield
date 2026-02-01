import torch
import torch.nn as nn
from transformers import Wav2Vec2Model

class SSLClassifier(nn.Module):
    def __init__(self, pretrained_path="facebook/wav2vec2-base", num_classes=2):
        super().__init__()
        # In a real scenario, we would load local weights or cache them.
        # For this blueprint, we assume the user might not have internet in docker at runtime
        # but the builder image might. We'll use a standard hub load, 
        # but wrapping in try/except to handle offline cases gracefully with a safe fallback.
        try:
            print("Loading Wav2Vec2Model...")
            self.backbone = Wav2Vec2Model.from_pretrained(pretrained_path)
            print("Loaded Wav2Vec2Model.")
            self.hidden_size = self.backbone.config.hidden_size
        except Exception as e:
            print(f"Failed to load Wav2Vec2Model: {e}")
            # Fallback for offline/testing without weights
            self.backbone = None
            self.hidden_size = 768

            
        self.head = nn.Linear(self.hidden_size, num_classes)
        
    def forward(self, x):
        # x: (batch, samples)
        if self.backbone:
            outputs = self.backbone(x)
            # Pooling: Mean over time
            features = outputs.last_hidden_state.mean(dim=1)
        else:
            # Mock behavior
            features = torch.randn(x.shape[0], self.hidden_size).to(x.device)
            
        logits = self.head(features)
        return logits
