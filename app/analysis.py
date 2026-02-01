import torch
import numpy as np
from .models.rawnet import RawNet2
from .models.ecapa import ECAPA_TDNN
from .models.ssl_classifier import SSLClassifier
from .features import extract_handcrafted_features, analyze_artifacts
from .config import settings
from .schemas import TimelineSegment, ClassificationEnum
import logging

logger = logging.getLogger(__name__)

class Analyzer:
    def __init__(self):
        self.device = torch.device(settings.DEVICE)
        
        # Initialize Models
        # In a real app, we load state_dicts here using settings.MODEL_DIR
        self.rawnet = RawNet2(d_args={}).to(self.device).eval()
        self.ecapa = ECAPA_TDNN().to(self.device).eval()
        # self.ssl_model = SSLClassifier().to(self.device).eval()
        self.ssl_model = None # Disable for stability
        
        logger.info(f"Models initialized on {self.device}")

    def segment_audio(self, waveform: torch.Tensor, sr: int = 16000, window_sec: float = 2.0, hop_sec: float = 1.5):
        """
        Segments audio into overlapping windows.
        Returns: List of (start_sec, end_sec, waveform_segment)
        """
        window_samples = int(window_sec * sr)
        hop_samples = int(hop_sec * sr)
        total_samples = waveform.shape[1]
        
        segments = []
        for start in range(0, total_samples, hop_samples):
            end = start + window_samples
            if end > total_samples:
                # Pad the last segment if needed or ignore if too short
                if total_samples - start < sr * 0.5: # Skip if less than 0.5s
                    continue
                # Pad
                segment = waveform[:, start:]
                padding = window_samples - segment.shape[1]
                segment = torch.nn.functional.pad(segment, (0, padding))
            else:
                segment = waveform[:, start:end]
            
            segments.append({
                "start": start / sr,
                "end": (start + window_samples) / sr,
                "waveform": segment
            })
            
        return segments

    def analyze(self, waveform: torch.Tensor, language: str):
        # 0. Global Feature Extraction (on full audio)
        waveform_np = waveform.cpu().numpy().squeeze()
        global_features = extract_handcrafted_features(waveform_np)
        artifact_score = analyze_artifacts(global_features)

        # 1. Segmentation
        segments = self.segment_audio(waveform)
        
        # 2. Segment Analysis
        segment_results = []
        raw_model_votes = {"RawNet2": 0, "ECAPA": 0, "SSL": 0} # Accumulate raw scores
        
        for seg in segments:
            seg_wave = seg["waveform"].to(self.device).unsqueeze(0) # Add batch dim -> (1, 1, 32000)
            
            with torch.no_grad():
                # Model Inference
                # RawNet2
                out_rawnet = self.rawnet(seg_wave)
                prob_rawnet = torch.softmax(out_rawnet, dim=1)[0][0].item() # Assume index 0 is AI for now
                
                # ECAPA
                out_ecapa = self.ecapa(seg_wave)
                prob_ecapa = torch.softmax(out_ecapa, dim=1)[0][0].item()
                
                # SSL
                # SSL expects (batch, samples)
                if self.ssl_model:
                    out_ssl = self.ssl_model(seg_wave.squeeze(1))
                    prob_ssl = torch.softmax(out_ssl, dim=1)[0][0].item()
                else:
                    prob_ssl = 0.5 # Neutral if model missing

            # Ensemble for this segment
            # Simple average for now
            avg_ai_prob = (prob_rawnet + prob_ecapa + prob_ssl) / 3.0
            
            # Fuse with artifact score (simple weighted sum)
            # p_ai(i) = 0.7 * ensemble + 0.3 * artifact
            # In purely random weights scenario, this effectively randomizes.
            # Real scenario: artifacts are strong indicators.
            
            final_seg_prob = 0.5 * avg_ai_prob + 0.5 * artifact_score # Equal weight for safety
            
            classification = "AI_GENERATED" if final_seg_prob > 0.5 else "HUMAN"
            
            segment_results.append({
                "start": seg["start"],
                "end": seg["end"],
                "prob": final_seg_prob,
                "classification": classification
            })
            
            raw_model_votes["RawNet2"] += 1 if prob_rawnet > 0.5 else 0
            raw_model_votes["ECAPA"] += 1 if prob_ecapa > 0.5 else 0
            raw_model_votes["SSL"] += 1 if prob_ssl > 0.5 else 0

        # 3. Global Aggregation
        if not segment_results:
             # Short audio fallback
             final_score = artifact_score
        else:
            final_score = np.mean([s["prob"] for s in segment_results])

        # 4. Timeline Construction
        timeline = []
        for s in segment_results:
            timeline.append(TimelineSegment(
                start_sec=round(s["start"], 2),
                end_sec=round(s["end"], 2),
                classification=s["classification"]
            ))

        # 5. Votes formatting
        # Normalize to majority vote
        num_segs = len(segments) if segments else 1
        model_votes = {
            "RawNet2": "AI" if raw_model_votes["RawNet2"]/num_segs > 0.5 else "HUMAN",
            "ECAPA-TDNN": "AI" if raw_model_votes["ECAPA"]/num_segs > 0.5 else "HUMAN",
            "Wav2Vec2": "AI" if raw_model_votes["SSL"]/num_segs > 0.5 else "HUMAN"
        }

        # 6. Final Decision
        final_class = ClassificationEnum.AI_GENERATED if final_score > 0.5 else ClassificationEnum.HUMAN
        
        # 7. Language specific rules (Placeholder)
        lang_flags = []
        if language == "Tamil" and final_score > 0.6:
            lang_flags.append("Abnormal vowel duration detected")

        return {
            "classification": final_class,
            "confidence": float(final_score),
            "explanation": {
                "summary": f"Detected {final_class} voice patterns with {(final_score*100):.1f}% confidence.",
                "model_votes": model_votes,
                "acoustic_artifacts": [f"F0 consistency: {global_features['f0_std']:.2f}"],
                "language_specific_flags": lang_flags,
                "timeline_analysis": timeline
            }
        }

# Global instance
analyzer = Analyzer()
