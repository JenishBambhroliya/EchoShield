#!/usr/bin/env python3
"""
API Key Management Tool for AI Voice Detection
Generate, list, and manage API keys for users
"""

import secrets
import string
import os
from typing import List, Dict

def generate_api_key(prefix: str = "sk_user") -> str:
    """Generate a secure API key"""
    random_part = ''.join(secrets.choice(string.ascii_lowercase + string.digits) for _ in range(24))
    return f"{prefix}_{random_part}"

def load_existing_keys() -> List[str]:
    """Load existing keys from .env file"""
    if os.path.exists('.env'):
        with open('.env', 'r') as f:
            for line in f:
                if line.startswith('API_KEYS='):
                    return [key.strip() for key in line.split('=')[1].split(',')]
    return ["sk_test_123456789"]  # Default

def save_keys(keys: List[str]):
    """Save keys to .env file"""
    env_content = f"""# AI Voice Detection API - Environment Configuration

# API Keys (comma-separated for multiple users)
API_KEYS={','.join(keys)}

# Model Configuration
MODEL_DIR=weights
DEVICE=cpu

# Debug Mode
DEBUG=False
"""
    with open('.env', 'w') as f:
        f.write(env_content)

def add_user_key(user_name: str) -> str:
    """Add a new API key for a user"""
    keys = load_existing_keys()
    new_key = generate_api_key(f"sk_{user_name.lower()}")
    keys.append(new_key)
    save_keys(keys)
    return new_key

def list_users() -> Dict[str, str]:
    """List all users and their API keys"""
    keys = load_existing_keys()
    users = {}
    for i, key in enumerate(keys):
        if key.startswith("sk_test_"):
            users["Admin"] = key
        else:
            user_name = key.split('_')[1] if '_' in key else f"User{i}"
            users[user_name.capitalize()] = key
    return users

def remove_user_key(user_name: str) -> bool:
    """Remove a user's API key"""
    keys = load_existing_keys()
    updated_keys = []
    removed = False
    
    for key in keys:
        if user_name.lower() in key.lower():
            removed = True
            continue
        updated_keys.append(key)
    
    if removed:
        save_keys(updated_keys)
    return removed

def main():
    print("🔑 AI Voice Detection API - Key Management")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. List all users and keys")
        print("2. Add new user key")
        print("3. Remove user key")
        print("4. Generate documentation")
        print("5. Exit")
        
        choice = input("\nEnter choice (1-5): ").strip()
        
        if choice == "1":
            print("\n📋 Current API Keys:")
            users = list_users()
            for user, key in users.items():
                print(f"  {user}: {key}")
        
        elif choice == "2":
            user_name = input("Enter user name: ").strip()
            if user_name:
                new_key = add_user_key(user_name)
                print(f"✅ Added key for {user_name}: {new_key}")
            else:
                print("❌ Invalid user name")
        
        elif choice == "3":
            user_name = input("Enter user name to remove: ").strip()
            if user_name:
                if remove_user_key(user_name):
                    print(f"✅ Removed key for {user_name}")
                else:
                    print(f"❌ User {user_name} not found")
            else:
                print("❌ Invalid user name")
        
        elif choice == "4":
            generate_docs()
        
        elif choice == "5":
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid choice")

def generate_docs():
    """Generate API documentation for sharing"""
    users = list_users()
    
    docs = f"""
# 🎤 AI Voice Detection API Documentation

## 🚀 Quick Start

### Base URL
```
http://your-server-ip:8001
```

### Authentication
Include this header in all requests:
```
x-api-key: YOUR_API_KEY
```

## 👥 Users and API Keys
"""
    
    for user, key in users.items():
        docs += f"""
### {user}
- **API Key**: `{key}`
- **Endpoint**: `POST /api/voice-detection`
"""
    
    docs += """
## 📝 Example Request

```bash
curl -X POST http://your-server-ip:8001/api/voice-detection \\
  -H "x-api-key: YOUR_API_KEY" \\
  -H "Content-Type: application/json" \\
  -d '{
    "language": "English",
    "audioFormat": "mp3", 
    "audioBase64": "BASE64_ENCODED_AUDIO"
  }'
```

## 🌍 Supported Languages
- English
- Tamil
- Hindi
- Malayalam
- Telugu

## 📊 Response Format
```json
{
  "status": "success",
  "language": "English",
  "classification": "HUMAN",
  "confidenceScore": 0.85,
  "explanation": {
    "summary": "Detected HUMAN voice patterns with 85.0% confidence.",
    "model_votes": {
      "RawNet2": "HUMAN",
      "ECAPA-TDNN": "HUMAN", 
      "Wav2Vec2": "HUMAN"
    },
    "acoustic_artifacts": ["F0 consistency: 1.85"],
    "timeline_analysis": [
      {"start_sec": 0.0, "end_sec": 2.0, "classification": "HUMAN"}
    ]
  }
}
```

## 📚 Full Documentation
Visit: `http://your-server-ip:8001/docs`
"""
    
    with open('API_DOCUMENTATION.md', 'w') as f:
        f.write(docs)
    
    print("📄 Documentation saved to 'API_DOCUMENTATION.md'")

if __name__ == "__main__":
    main()
