import torch
import torch.nn as nn
import torch.nn.functional as F

class RawNet2(nn.Module):
    def __init__(self, d_args):
        super(RawNet2, self).__init__()
        # Simplified RawNet2 Architecture Implementation
        # This is a placeholder for the full architecture.
        # A full implementation typically involves SincNet filters + ResBlocks + GRU.
        
        self.conv1 = nn.Conv1d(1, 128, kernel_size=3, stride=3)
        self.bn1 = nn.BatchNorm1d(128)
        self.act = nn.LeakyReLU(0.2)
        
        self.gru = nn.GRU(128, 1024, batch_first=True)
        self.fc = nn.Linear(1024, 2) # Real vs Fake

    def forward(self, x):
        # x: (batch, 1, samples)
        x = self.conv1(x)
        x = self.bn1(x)
        x = self.act(x)
        
        # (batch, channels, time) -> (batch, time, channels)
        x = x.transpose(1, 2)
        
        _, h_n = self.gru(x)
        # h_n: (num_layers, batch, hidden_size)
        x = h_n[-1] 
        
        output = self.fc(x)
        return output
