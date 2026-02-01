from pydantic import BaseModel, Field, validator
from typing import List, Dict, Union, Optional
from enum import Enum

class LanguageEnum(str, Enum):
    TAMIL = "Tamil"
    ENGLISH = "English"
    HINDI = "Hindi"
    MALAYALAM = "Malayalam"
    TELUGU = "Telugu"

class ClassificationEnum(str, Enum):
    AI_GENERATED = "AI_GENERATED"
    HUMAN = "HUMAN"

class TimelineSegment(BaseModel):
    start_sec: float
    end_sec: float
    classification: str # HUMAN, AI_GENERATED, or UNCERTAIN

class Explanation(BaseModel):
    summary: str
    model_votes: Dict[str, str] = Field(default_factory=dict)
    acoustic_artifacts: List[str] = Field(default_factory=list)
    language_specific_flags: List[str] = Field(default_factory=list)
    code_switching: bool = False
    partial_ai_detected: bool = False
    timeline_analysis: List[TimelineSegment] = Field(default_factory=list)

class VoiceAnalysisRequest(BaseModel):
    language: LanguageEnum
    audioFormat: str = Field(..., pattern="^mp3$")
    audioBase64: str

class VoiceAnalysisResponse(BaseModel):
    status: str
    language: str
    classification: ClassificationEnum
    confidenceScore: float = Field(..., ge=0.0, le=1.0)
    explanation: Explanation
