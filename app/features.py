import numpy as np
import librosa
import scipy.stats

def extract_handcrafted_features(waveform_np: np.ndarray, sr: int = 16000):
    """
    Extracts acoustic features useful for deepfake detection.
    
    Features:
    - Zero Crossing Rate
    - Spectral Centroid
    - Spectral Flatness
    - RMS Energy (for silence detection mainly)
    - F0 statistics (mean, std)
    """
    
    # 1. Spectral Features
    zcr = librosa.feature.zero_crossing_rate(waveform_np).mean()
    centroid = librosa.feature.spectral_centroid(y=waveform_np, sr=sr).mean()
    flatness = librosa.feature.spectral_flatness(y=waveform_np).mean()
    
    # 2. Pitch (F0) Analysis using Yin or Pyin
    # Using simple estimate for speed
    f0, voiced_flag, voiced_probs = librosa.pyin(waveform_np, fmin=librosa.note_to_hz('C2'), fmax=librosa.note_to_hz('C7'))
    f0_mean = np.nanmean(f0) if np.any(~np.isnan(f0)) else 0.0
    f0_std = np.nanstd(f0) if np.any(~np.isnan(f0)) else 0.0
    
    # 3. Jitter/Shimmer approximations (usually requires precise epoch detection)
    # We will use simple variance of diffs as proxies if needed, 
    # but for now we'll stick to spectral features + F0 which are robust.
    
    return {
        "zcr": float(zcr),
        "spectral_centroid": float(centroid),
        "spectral_flatness": float(flatness),
        "f0_mean": float(f0_mean),
        "f0_std": float(f0_std)
    }

def analyze_artifacts(features: dict) -> float:
    """
    Returns a 'fake probability' score based on heuristics of features.
    This is a simplistic fallback or auxiliary signal.
    """
    score = 0.0
    
    # Heuristic: AI voices often have very stable pitch (low std) or unnatural flatness
    if features["f0_std"] < 5.0 and features["f0_mean"] > 50: # Very flat pitch
        score += 0.3
        
    if features["spectral_flatness"] < 0.001: # Extremely tonal/buzzy
        score += 0.2
        
    return min(score, 1.0)
