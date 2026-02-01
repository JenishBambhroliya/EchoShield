import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import sys
import os

# Add parent dir to path to import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.models.rawnet import RawNet2
from app.models.ecapa import ECAPA_TDNN
from training.augment import AudioAugmentor

class VoiceDataset(Dataset):
    def __init__(self, data_list, augment=False):
        # data_list: list of (path, label)
        self.data_list = data_list
        self.augmentor = AudioAugmentor() if augment else None

    def __len__(self):
        return len(self.data_list)

    def __getitem__(self, idx):
        # Placeholder loading
        # path, label = self.data_list[idx]
        # waveform, sr = torchaudio.load(path)
        # ... preprocess ...
        
        # Mock data for runnable script
        waveform = torch.randn(1, 32000) # 2 sec
        label = torch.randint(0, 2, (1,)).item()
        
        if self.augmentor:
            waveform = self.augmentor.augment(waveform)
            
        return waveform, label

def train(model_name="rawnet"):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    
    if model_name == "rawnet":
        model = RawNet2(d_args={}).to(device)
    elif model_name == "ecapa":
        model = ECAPA_TDNN().to(device)
    else:
        print("Unknown model")
        return

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=1e-4)
    
    # Mock Dataset
    dataset = VoiceDataset([("mock", 0)] * 100, augment=True)
    loader = DataLoader(dataset, batch_size=8, shuffle=True)
    
    print(f"Starting training for {model_name} on {device}")
    
    for epoch in range(1): # Demo loop
        model.train()
        total_loss = 0
        for batch_idx, (data, target) in enumerate(loader):
            data, target = data.to(device), target.to(device)
            
            optimizer.zero_grad()
            output = model(data)
            loss = criterion(output, target)
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
            
            if batch_idx % 5 == 0:
                print(f"Epoch {epoch} [{batch_idx}/{len(loader)}] Loss: {loss.item():.4f}")
                
    # Save
    os.makedirs("weights", exist_ok=True)
    torch.save(model.state_dict(), f"weights/{model_name}_final.pth")
    print("Training complete, weights saved.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=str, default="rawnet", choices=["rawnet", "ecapa"])
    args = parser.parse_args()
    train(args.model)
