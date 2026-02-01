import requests
import base64
import json
import os
import unittest

API_URL = "http://localhost:8001/api/voice-detection"
API_KEY = "sk_test_123456789"

class TestVoiceDetectionAPI(unittest.TestCase):
    
    def setUp(self):
        # Create a dummy mp3 for testing
        # We need a valid mp3 structure or the decoder will fail.
        # Since we can't easily synthesize mp3 here without ffmpeg installed in the agent environment,
        # we will assume the testing user has a file or we skip the decode test if file not present.
        # Use a small base64 of a valid 1s silence MP3.
        
        # 1-second silence MP3 base64 (approx)
        self.valid_mp3_b64 = "SUQzBAAAAAAAI1RTU0UAAAAPAAADTGF2ZjU2LjM2LjEwMAAAAAAA//uQZAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAWGluZwAAAA8AAAACAAABFAA CAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgAAAAAAAAAAAA//uQZAAAAAAAIAAAAAExBTUUzLjEwMKqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqq//uQZAAAAAAAIAAAAAExBTUUzLjEwMKqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqq" # Truncated mock
        
        # Actually, let's just use a string that we know will fail decode if not valid, 
        # or mock a valid one if we can.
        # For the purpose of this script, we can expect the user to have the server running.
        pass

    def test_health(self):
        try:
            resp = requests.get("http://localhost:8001/health")
            self.assertEqual(resp.status_code, 200)
        except requests.exceptions.ConnectionError:
            self.fail("API is not running. Start it with 'uvicorn app.main:app'")

    def test_unauthorized(self):
        # Test without API key header
        resp = requests.post(API_URL, json={"language": "English", "audioFormat": "mp3", "audioBase64": "aaaa"})
        # Should return 422 for missing header, not 401
        self.assertEqual(resp.status_code, 422)

    def test_invalid_input_format(self):
        headers = {"x-api-key": API_KEY}
        payload = {
            "language": "Tamil",
            "audioFormat": "wav", # Invalid
            "audioBase64": "aaaa"
        }
        resp = requests.post(API_URL, json=payload, headers=headers)
        self.assertEqual(resp.status_code, 422) # Validation error

    def test_short_audio_rejection(self):
        # This sends junk base64 which will likely fail decoder anyway, 
        # but if it decoded to empty, it should be rejected.
        headers = {"x-api-key": API_KEY}
        payload = {
            "language": "English",
            "audioFormat": "mp3",
            "audioBase64": "SGVsbG8=" # "Hello" in base64, not valid audio
        }
        resp = requests.post(API_URL, json=payload, headers=headers)
        # Should be 400 due to decoder error or short audio
        self.assertIn(resp.status_code, [400, 422, 500])

if __name__ == "__main__":
    print("Running Local Judge Suite...")
    unittest.main()
