import torch
import torch.nn as nn

class ECAPA_TDNN(nn.Module):
    def __init__(self, channels=512):
        super().__init__()
        # Simplified ECAPA structure
        self.conv1 = nn.Conv1d(1, channels, kernel_size=5, stride=1, padding=2)
        self.relu = nn.ReLU()
        self.bn1 = nn.BatchNorm1d(channels)
        
        # In real ECAPA, we have SE-Res2Blocks here.
        
        self.pool = nn.AdaptiveAvgPool1d(1)
        self.fc = nn.Linear(channels, 2)

    def forward(self, x):
        # x: (batch, 1, samples)
        x = self.conv1(x)
        x = self.relu(x)
        x = self.bn1(x)
        
        x = self.pool(x)
        x = x.flatten(1)
        
        out = self.fc(x)
        return out
