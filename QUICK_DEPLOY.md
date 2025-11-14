# 🚀 KURO - 5-Minute Quick Deploy

## ⚡ Super Fast Deployment

### Step 1: Get Your Credentials (2 minutes)

#### Agora (Already have these!)
\`\`\`env
AGORA_APP_ID=eff881b13b22477bb7b57e744d2b76cc
AGORA_APP_CERTIFICATE=69523e9c1d664e7e985b4c5d9eaeaa25
AGORA_CUSTOMER_ID=21ced137e0a9405682b37e9f5b86a80c
AGORA_CUSTOMER_SECRET=3948036778b740f290b91f734808985f
AGORA_API_KEY=21ced137e0a9405682b37e9f5b86a80c
\`\`\`

### Step 2: Configure Environment (1 minute)

\`\`\`bash
# Copy example
cp backend/.env.example .env

# Add your Agora credentials
nano .env
\`\`\`

Paste the Agora credentials above into `.env`.

### Step 3: Deploy (2 minutes)

#### Option A: Local (Fastest)
\`\`\`bash
# Make script executable
chmod +x deploy.sh

# Deploy
./deploy.sh
\`\`\`

#### Option B: Google Cloud (Production)
\`\`\`bash
# Make script executable
chmod +x deploy-gcp.sh

# Deploy
./deploy-gcp.sh
\`\`\`

### Step 4: Test (30 seconds)

\`\`\`bash
# Test health
curl http://localhost:8080/api/health

# Test Agora
curl http://localhost:8080/api/v1/agora/languages
\`\`\`

## ✅ Expected Output

### Health Check
\`\`\`json
{
  "status": "healthy",
  "agora": "configured",
  "app_id": "eff881b13b22477bb7b57e744d2b76cc",
  "languages": 12
}
\`\`\`

### Languages
\`\`\`json
{
  "success": true,
  "count": 12,
  "languages": [
    {"code": "hi-IN", "name": "हिन्दी - Hindi"},
    {"code": "en-IN", "name": "English (India)"},
    ...
  ]
}
\`\`\`

## 🎉 Done!

Your KURO app is now running at:
- **Web UI**: http://localhost:8080
- **API Docs**: http://localhost:8080/docs
- **Health**: http://localhost:8080/api/health

## 🐛 Troubleshooting

### "Docker not found"
\`\`\`bash
# Install Docker
# macOS: https://docs.docker.com/desktop/install/mac-install/
# Linux: sudo apt-get install docker.io docker-compose
\`\`\`

### "Permission denied"
\`\`\`bash
chmod +x deploy.sh
chmod +x deploy-gcp.sh
\`\`\`

### "Port 8080 already in use"
\`\`\`bash
# Stop existing process
lsof -ti:8080 | xargs kill -9

# Or change port in docker-compose.yml
ports:
  - "8081:8080"
\`\`\`

## 📚 Full Documentation

- **Complete Guide**: `DEPLOYMENT_GUIDE.md`
- **Production Setup**: `PRODUCTION_DEPLOYMENT.md`
- **Status**: `DEPLOYMENT_COMPLETE.md`

## 🎯 Next Steps

1. ✅ Deployment complete
2. 🎨 Build UI (Task 15)
3. 🔐 Complete Agora token auth (Task 16)
4. 📹 Create demo video (Task 18)
5. 🏆 Win hackathon!
