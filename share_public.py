# 🌐 Make API Public with ngrok (Quick Testing)

import subprocess
import os
import time

def start_ngrok():
    """Start ngrok to expose local API to internet"""
    print("🚀 Starting ngrok to expose your API to the world...")
    
    # Check if ngrok is installed
    try:
        subprocess.run(["ngrok", "version"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ ngrok not found. Installing...")
        # Download ngrok
        if os.name == 'nt':  # Windows
            subprocess.run(["curl", "-o", "ngrok.zip", "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip"], check=True)
            subprocess.run(["tar", "-xf", "ngrok.zip"], check=True)
        else:  # Linux/Mac
            subprocess.run(["curl", "-o", "ngrok.zip", "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.zip"], check=True)
            subprocess.run(["unzip", "ngrok.zip"], check=True)
    
    # Start ngrok tunnel
    print("📡 Creating tunnel for port 8001...")
    try:
        # Start ngrok in background
        process = subprocess.Popen(["ngrok", "http", "8001"], 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE)
        
        # Wait a moment for ngrok to start
        time.sleep(3)
        
        # Get the public URL
        result = subprocess.run(["curl", "-s", "http://localhost:4040/api/tunnels"], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            import json
            tunnels = json.loads(result.stdout)
            public_url = tunnels['tunnels'][0]['public_url']
            
            print(f"✅ Your API is now public!")
            print(f"🌐 Public URL: {public_url}")
            print(f"📚 API Docs: {public_url}/docs")
            print(f"🔑 Test with: curl -H 'x-api-key: sk_test_123456789' {public_url}/health")
            
            return public_url
        else:
            print("❌ Failed to get ngrok URL")
            return None
            
    except Exception as e:
        print(f"❌ Error starting ngrok: {e}")
        return None

def create_sharing_instructions(public_url):
    """Create instructions for sharing API"""
    instructions = f"""
# 🌍 Your AI Voice Detection API is Now Live!

## 🔗 Public URLs
- **API Base URL**: {public_url}
- **API Documentation**: {public_url}/docs
- **Health Check**: {public_url}/health

## 🔑 API Keys to Share
1. **Test Key**: `sk_test_123456789`
2. **User 1**: `sk_user1_abc123` (add more with manage_keys.py)

## 📝 How Users Can Test

### Health Check
```bash
curl -H "x-api-key: sk_test_123456789" {public_url}/health
```

### Voice Analysis
```bash
curl -X POST {public_url}/api/voice-detection \\
  -H "x-api-key: sk_test_123456789" \\
  -H "Content-Type: application/json" \\
  -d '{{
    "language": "English",
    "audioFormat": "mp3",
    "audioBase64": "BASE64_AUDIO_HERE"
  }}'
```

## 🌍 Supported Languages
- English, Tamil, Hindi, Malayalam, Telugu

## ⚠️ Important Notes
- This ngrok URL is temporary (expires when you stop ngrok)
- For permanent deployment, use Railway, Render, or VPS (see DEPLOYMENT.md)
- Monitor your API usage and costs
"""
    
    with open('SHARING_INSTRUCTIONS.md', 'w') as f:
        f.write(instructions)
    
    print("📄 Sharing instructions saved to 'SHARING_INSTRUCTIONS.md'")

if __name__ == "__main__":
    url = start_ngrok()
    if url:
        create_sharing_instructions(url)
        print("\n🎉 Your API is ready to share!")
        print("💡 Keep this terminal open to maintain the public URL")
        print("⏹️  Press Ctrl+C to stop sharing")
