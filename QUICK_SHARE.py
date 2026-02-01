#!/usr/bin/env python3
"""
Quick API Sharing Guide
"""

print("""
🌍 SHARE YOUR AI VOICE DETECTION API WORLDWIDE
=============================================

📋 STEP 1: Prepare Your Code
✅ Your code is ready with multiple API keys support
✅ Dockerfile is configured
✅ Environment variables are set

🚀 STEP 2: Choose Deployment Method

1️⃣  RAILWAY (Easiest - Free Tier)
   • Go to: https://railway.app
   • Click "Deploy from GitHub repo"
   • Select your repository
   • Get public URL instantly
   • Example: https://your-api.up.railway.app

2️⃣  RENDER (Free Tier)
   • Go to: https://render.com
   • Connect GitHub
   • New Web Service
   • Build: pip install -r requirements.txt
   • Start: uvicorn app.main:app --host 0.0.0.0 --port 8000
   • Example: https://your-api.onrender.com

3️⃣  NGROK (Quick Testing)
   • Download: https://ngrok.com/download
   • Run: ngrok http 8001
   • Get temporary public URL
   • Example: https://abc123.ngrok.io

4️⃣  VPS (Full Control)
   • DigitalOcean/Linode/Vultr ($5/month)
   • Install Docker
   • docker build -t voice-api .
   • docker run -p 80:8000 voice-api

🔑 STEP 3: Share with Users

Once deployed, share:
• API URL: https://your-public-url.com
• API Key: sk_test_123456789 (or create new ones)
• Documentation: https://your-public-url.com/docs

📝 Example Usage for Your Users:
curl -X POST https://your-public-url.com/api/voice-detection \\
  -H "x-api-key: sk_test_123456789" \\
  -H "Content-Type: application/json" \\
  -d '{
    "language": "English",
    "audioFormat": "mp3",
    "audioBase64": "BASE64_AUDIO"
  }'

🎯 RECOMMENDATION:
Start with Railway for free, easy deployment!
""")

if __name__ == "__main__":
    input("Press Enter to continue...")
