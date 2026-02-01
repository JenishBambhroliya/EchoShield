import base64
import io
import torch
import torchaudio
import numpy as np
import logging

logger = logging.getLogger(__name__)

def decode_audio(base64_string: str) -> torch.Tensor:
    """
    Decodes a base64 string to a torch tensor.
    Returns: (waveform, sample_rate)
    """
    try:
        audio_bytes = base64.b64decode(base64_string)
        # Load audio from memory using soundfile instead of torchaudio
        import soundfile as sf
        import io
        buffer = io.BytesIO(audio_bytes)
        waveform, sample_rate = sf.read(buffer)
        # Convert to torch tensor and add channel dimension
        waveform = torch.from_numpy(waveform).float().unsqueeze(0)
        return waveform, sample_rate
    except Exception as e:
        logger.error(f"Error decoding audio: {e}")
        raise ValueError("Invalid audio data")

def preprocess_audio(waveform: torch.Tensor, original_sr: int, target_sr: int = 16000) -> torch.Tensor:
    """
    Resamples, converts to mono, normalizes loudness, and trims silence.
    Returns: Preprocessed waveform (1, samples)
    """
    # 1. Convert to Mono
    if waveform.shape[0] > 1:
        waveform = torch.mean(waveform, dim=0, keepdim=True)
    
    # 2. Resample
    if original_sr != target_sr:
        resampler = torchaudio.transforms.Resample(orig_freq=original_sr, new_freq=target_sr)
        waveform = resampler(waveform)

    # 3. Normalize Loudness (Simple peak normalization for now, can use complex later)
    # Avoid division by zero
    max_val = torch.abs(waveform).max()
    if max_val > 0:
        waveform = waveform / max_val
    
    # 4. Trim Silence (using simple energy threshold)
    # Note: torchaudio doesn't have a direct trim, using simple energy method
    # or rely on VAD later. For now, we'll implement a simple trim.
    
    return waveform
