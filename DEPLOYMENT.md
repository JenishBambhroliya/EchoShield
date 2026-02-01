# 🌍 Deploy AI Voice Detection API Worldwide

## Option 1: Railway (Easiest)
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

## Option 2: Render
1. Push your code to GitHub
2. Go to render.com
3. Connect your GitHub repo
4. Select "Web Service"
5. Set build command: `pip install -r requirements.txt`
6. Set start command: `uvicorn app.main:app --host 0.0.0.0 --port 8000`

## Option 3: Heroku
```bash
# Install Heroku CLI
heroku login
heroku create your-api-name

# Set environment variables
heroku config:set API_KEYS=sk_test_123456789,sk_user1_abc123

# Deploy
git add .
git commit -m "Deploy API"
git push heroku main
```

## Option 4: VPS (DigitalOcean/Linode/Vultr)
```bash
# On your server:
git clone https://github.com/yourusername/ai_voice_detection.git
cd ai_voice_detection

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Build and run
docker build -t voice-detection-api .
docker run -d -p 80:8000 --env-file .env voice-detection-api
```

## Option 5: AWS/GCP/Azure
Use their container services:
- AWS: ECS or App Runner
- GCP: Cloud Run  
- Azure: Container Instances

## 🔧 Environment Setup

Create `.env` file:
```bash
API_KEYS=sk_test_123456789,sk_user1_abc123,sk_user2_def456
DEVICE=cpu
DEBUG=False
```

## 📋 What to Share with Users

Once deployed, share:
- **API URL**: `https://your-app-name.railway.app`
- **API Key**: Their unique key
- **Documentation**: `https://your-app-name.railway.app/docs`

## 🚀 Quick Deployment Steps

1. **Choose a platform** (Railway recommended for beginners)
2. **Push code to GitHub**
3. **Set environment variables**
4. **Deploy**
5. **Test the public URL**
6. **Share API keys with users**

## 💰 Estimated Costs
- **Free tier**: Railway, Render, Heroku (limited hours)
- **Paid**: $5-20/month for reliable service

## 🔒 Security Notes
- Use HTTPS (provided by most platforms)
- Set rate limits
- Monitor API usage
- Rotate keys periodically
