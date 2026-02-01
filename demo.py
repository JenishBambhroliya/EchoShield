#!/usr/bin/env python3
"""
Demo script for AI Voice Detection API
Tests the API with a sample audio file
"""

import requests
import base64
import json
import os

API_URL = "http://localhost:8001/api/voice-detection"
API_KEY = "sk_test_123456789"

def create_sample_audio_base64():
    """
    Creates a simple sine wave audio sample and returns it as base64
    This simulates a human voice pattern for testing
    """
    import numpy as np
    import soundfile as sf
    import io
    
    # Generate a simple sine wave (440 Hz, 2 seconds)
    sample_rate = 16000
    duration = 2.0
    frequency = 440  # A4 note
    
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    # Create a more complex waveform that resembles human speech patterns
    waveform = np.sin(2 * np.pi * frequency * t) * 0.3
    waveform += np.sin(2 * np.pi * frequency * 2 * t) * 0.2  # Harmonic
    waveform += np.sin(2 * np.pi * frequency * 0.5 * t) * 0.1  # Subharmonic
    
    # Add some envelope to make it more natural
    envelope = np.exp(-t * 0.5)  # Decay envelope
    waveform = waveform * envelope
    
    # Convert to 16-bit PCM
    waveform_int16 = (waveform * 32767).astype(np.int16)
    
    # Save to memory as MP3 (need to convert WAV to MP3)
    buffer = io.BytesIO()
    sf.write(buffer, waveform_int16, sample_rate, format='WAV')
    buffer.seek(0)
    
    # Convert WAV to MP3 using pydub
    from pydub import AudioSegment
    wav_audio = AudioSegment.from_wav(buffer)
    mp3_buffer = io.BytesIO()
    wav_audio.export(mp3_buffer, format="mp3")
    
    # Convert to base64
    audio_bytes = mp3_buffer.getvalue()
    audio_b64 = base64.b64encode(audio_bytes).decode('utf-8')
    
    return audio_b64

def test_voice_detection():
    """Test the voice detection API with sample audio"""
    
    print("🎤 AI Voice Detection API Demo")
    print("=" * 40)
    
    # Create sample audio
    print("📝 Creating sample audio...")
    audio_b64 = create_sample_audio_base64()
    
    # Test different languages
    languages = ["English", "Tamil", "Hindi", "Malayalam", "Telugu"]
    
    for language in languages:
        print(f"\n🌍 Testing {language} language...")
        
        # Prepare request
        headers = {
            "x-api-key": API_KEY,
            "Content-Type": "application/json"
        }
        
        payload = {
            "language": language,
            "audioFormat": "mp3",
            "audioBase64": audio_b64
        }
        
        try:
            # Send request
            response = requests.post(API_URL, json=payload, headers=headers)
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Success!")
                print(f"   Classification: {result['classification']}")
                print(f"   Confidence: {result['confidenceScore']:.2%}")
                print(f"   Model Votes: {result['explanation']['model_votes']}")
                print(f"   Timeline: {len(result['explanation']['timeline_analysis'])} segments")
            else:
                print(f"❌ Error: {response.status_code}")
                print(f"   Message: {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection error: {e}")
    
    print("\n🎯 Demo completed!")

def test_health():
    """Test the health endpoint"""
    print("🏥 Testing health endpoint...")
    try:
        response = requests.get("http://localhost:8001/health")
        if response.status_code == 200:
            print("✅ Server is healthy")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot connect to server: {e}")

if __name__ == "__main__":
    test_health()
    test_voice_detection()
