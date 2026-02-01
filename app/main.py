from fastapi import FastAPI, Header, HTTPException, Request, Depends
from fastapi.responses import JSONResponse
from .schemas import VoiceAnalysisRequest, VoiceAnalysisResponse, Explanation, ClassificationEnum
from .config import settings
from .audio_utils import decode_audio, preprocess_audio
from .analysis import analyzer
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Voice Detection API", version="1.0.0")

async def verify_api_key(x_api_key: str = Header(None)):
    valid_keys = settings.get_valid_keys()
    if x_api_key not in valid_keys:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return x_api_key

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "error", "message": exc.detail},
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global error: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"status": "error", "message": "Internal Server Error"},
    )

@app.post("/api/voice-detection", response_model=VoiceAnalysisResponse)
async def detect_voice(request: VoiceAnalysisRequest, api_key: str = Depends(verify_api_key)):
    logger.info(f"Received request for language: {request.language}")
    
    try:
        # Decode and Preprocess
        waveform, sr = decode_audio(request.audioBase64)
        processed_waveform = preprocess_audio(waveform, sr)
        
        # Guardrails
        if processed_waveform.shape[1] / 16000 < 1.0:
            raise HTTPException(status_code=400, detail="Audio too short (<1s)")

        # Analyze
        result = analyzer.analyze(processed_waveform, request.language)
        
        return VoiceAnalysisResponse(
            status="success",
            language=request.language,
            classification=result["classification"],
            confidenceScore=result["confidence"],
            explanation=Explanation(**result["explanation"])
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Processing error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal processing error")

@app.get("/health")
def health_check():
    return {"status": "ok"}
