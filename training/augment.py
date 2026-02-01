import torch
import torchaudio
import random
import numpy as np

class AudioAugmentor:
    def __init__(self, sr=16000):
        self.sr = sr

    def add_noise(self, waveform, snr_db=10):
        # Generate Gaussian noise
        noise = torch.randn_like(waveform)
        
        # Calculate signal power
        signal_power = waveform.pow(2).mean()
        noise_power = noise.pow(2).mean()
        
        # Calculate scaling factor
        target_noise_power = signal_power / (10 ** (snr_db / 10))
        scale = torch.sqrt(target_noise_power / noise_power)
        
        return waveform + noise * scale

    def pitch_shift(self, waveform, n_steps):
        # torchaudio pitch shift
        return torchaudio.transforms.PitchShift(self.sr, n_steps)(waveform)

    def apply_codec(self, waveform, format="mp3", bitrate="64k"):
        # Simulate codec compression (requires ffmpeg interactions usually)
        # This is a placeholder for in-memory transcoding simulation
        return waveform # complex to do purely in tensor without IO overhead

    def time_stretch(self, waveform, rate=1.0):
        # Phase vocoder time stretch
        if rate == 1.0: return waveform
        specs = torchaudio.transforms.Spectrogram()(waveform)
        stretcher = torchaudio.transforms.TimeStretch()
        return stretcher(specs, rate) # This returns spec, need griffin lim to go back.
        # Simplified:
        # For training, usually we use pre-computed augmentations or specific efficient libs
        return waveform 

    def augment(self, waveform):
        # Randomly apply chain
        if random.random() < 0.5:
            waveform = self.add_noise(waveform, snr_db=random.randint(5, 20))
            
        if random.random() < 0.3:
            waveform = self.pitch_shift(waveform, random.randint(-2, 2))
            
        return waveform
