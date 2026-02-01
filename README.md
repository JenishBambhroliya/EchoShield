# AI-Generated Voice Detection API

A robust, containerized REST API to detect AI-generated voice samples in 5 languages (Tamil, English, Hindi, Malayalam, Telugu). This system uses a hybrid approach of deep learning models (RawNet2, Wav2Vec2, ECAPA-TDNN) and signal processing artifacts.

## Features

- **Multi-Language Support**: Tamil, English, Hindi, Malayalam, Telugu.
- **Deepfake Detection**: Uses an ensemble of RawNet2, ECAPA-TDNN, and SSL classifiers.
- **Timeline Analysis**: Detects hybrid human-AI audio (e.g., first 10s human, next 10s AI).
- **Explainability**: Returns acoustic artifacts, model votes, and confidence scores.
- **Secure**: API Key authentication.
- **Privacy**: No audio storage; in-memory processing only.

## Quick Start

### 1. Run with Docker (Recommended)

```bash
# Build the image
docker build -t voice-detection-api .

# Run the container
docker run -p 8000:8000 -e API_KEY=sk_test_123456789 voice-detection-api
```

### 2. Run Locally

**Prerequisites**: Python 3.10+, ffmpeg installed and in PATH.

```bash
# Install dependencies
pip install -r requirements.txt

# Run the API
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## API Usage

### Endpoint: `POST /api/voice-detection`

**Headers:**
- `x-api-key`: `sk_test_123456789` (or your configured key)
- `Content-Type`: `application/json`

**Body:**
```json
{
  "language": "Tamil",
  "audioFormat": "mp3",
  "audioBase64": "SUQzBAAAAAAAI1..."
}
```

**Response:**
```json
{
  "status": "success",
  "language": "Tamil",
  "classification": "AI_GENERATED",
  "confidenceScore": 0.91,
  "explanation": {
    "summary": "Detected AI_GENERATED voice patterns with 91.0% confidence.",
    "model_votes": {
        "RawNet2": "AI",
        "ECAPA-TDNN": "AI",
        "Wav2Vec2": "AI"
    },
    "acoustic_artifacts": ["F0 consistency: 2.10"],
    "timeline_analysis": [
        {"start_sec": 0.0, "end_sec": 2.0, "classification": "AI_GENERATED"}
    ]
  }
}
```

## Training Models

The repository contains scripts to train the models if you have the datasets.

```bash
# Train RawNet2
python training/train_loop.py --model rawnet

# Train ECAPA-TDNN
python training/train_loop.py --model ecapa
```

## Testing

Run the local judge suite to verify the API:

```bash
python tests/judge_suite.py
```

## Project Structure
- `app/`: Core application (FastAPI)
    - `models/`: PyTorch model definitions
    - `analysis.py`: Inference and Fusion logic
- `training/`: Data augmentation and training loops
- `tests/`: Automated test suite
