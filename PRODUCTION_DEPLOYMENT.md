# 🚀 KURO Production Deployment - Complete Guide

## 📋 Quick Start

### Prerequisites Checklist
- [ ] Docker installed
- [ ] Google Cloud SDK installed
- [ ] Agora account with App ID and credentials
- [ ] Firebase project created
- [ ] Domain name (optional)

### 5-Minute Deployment

\`\`\`bash
# 1. Clone and setup
git clone https://github.com/yourusername/kuro.git
cd kuro
cp backend/.env.example .env

# 2. Add your credentials to .env
nano .env

# 3. Deploy locally
./deploy.sh

# OR deploy to GCP
./deploy-gcp.sh
\`\`\`

## 🏗️ Architecture Overview

\`\`\`
┌─────────────────────────────────────────────────────────────┐
│                     KURO Production Stack                    │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐  │
│  │   Nginx      │───▶│  FastAPI     │───▶│  Firebase    │  │
│  │  (Reverse    │    │  Backend     │    │  Firestore   │  │
│  │   Proxy)     │    │              │    │              │  │
│  └──────────────┘    └──────────────┘    └──────────────┘  │
│         │                    │                    │          │
│         │                    │                    │          │
│         ▼                    ▼                    ▼          │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐  │
│  │   SSL/TLS    │    │    Redis     │    │    Agora     │  │
│  │  Certificate │    │   (Cache)    │    │     RTC      │  │
│  └──────────────┘    └──────────────┘    └──────────────┘  │
│                                                               │
└─────────────────────────────────────────────────────────────┘
\`\`\`

## 🔐 Security Setup

### 1. Agora Credentials

Get from [Agora Console](https://console.agora.io/):

\`\`\`env
AGORA_APP_ID=eff881b13b22477bb7b57e744d2b76cc
AGORA_APP_CERTIFICATE=69523e9c1d664e7e985b4c5d9eaeaa25
AGORA_CUSTOMER_ID=21ced137e0a9405682b37e9f5b86a80c
AGORA_CUSTOMER_SECRET=3948036778b740f290b91f734808985f
AGORA_API_KEY=21ced137e0a9405682b37e9f5b86a80c
\`\`\`

**Important:** 
- Never commit these to git
- Use Secret Manager in production
- Rotate regularly

### 2. Firebase Setup

1. Create project at [Firebase Console](https://console.firebase.google.com/)
2. Enable Firestore Database
3. Enable Authentication
4. Download service account key
5. Add to `.env`:

\`\`\`env
FIREBASE_PROJECT_ID=kuro-health
FIREBASE_PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n"
FIREBASE_CLIENT_EMAIL=firebase-adminsdk@kuro-health.iam.gserviceaccount.com
\`\`\`

### 3. Google Cloud Setup

\`\`\`bash
# Create project
gcloud projects create kuro-health

# Set project
gcloud config set project kuro-health

# Enable APIs
gcloud services enable \
    cloudbuild.googleapis.com \
    run.googleapis.com \
    secretmanager.googleapis.com
\`\`\`

## 🐳 Docker Deployment

### Local Development

\`\`\`bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
\`\`\`

### Production Docker

\`\`\`bash
# Build production image
docker build -t kuro-backend:prod .

# Run with production settings
docker run -d \
    --name kuro-backend \
    -p 8080:8080 \
    --env-file .env \
    --restart unless-stopped \
    kuro-backend:prod
\`\`\`

## ☁️ Google Cloud Platform Deployment

### Method 1: Automated Script

\`\`\`bash
./deploy-gcp.sh
\`\`\`

### Method 2: Manual Deployment

\`\`\`bash
# 1. Build image
gcloud builds submit --tag gcr.io/kuro-health/kuro-backend

# 2. Deploy to Cloud Run
gcloud run deploy kuro-backend \
    --image gcr.io/kuro-health/kuro-backend \
    --region us-central1 \
    --platform managed \
    --allow-unauthenticated \
    --max-instances 10 \
    --memory 2Gi \
    --cpu 2

# 3. Get URL
gcloud run services describe kuro-backend \
    --region us-central1 \
    --format 'value(status.url)'
\`\`\`

### Method 3: CI/CD with GitHub Actions

1. Add secrets to GitHub repository:
   - `GCP_PROJECT_ID`
   - `GCP_SA_KEY` (service account JSON)

2. Push to main branch:
\`\`\`bash
git push origin main
\`\`\`

3. GitHub Actions will automatically:
   - Run tests
   - Build Docker image
   - Deploy to Cloud Run
   - Run health checks

## 🌐 Domain Configuration

### Setup Custom Domain

\`\`\`bash
# Map domain to Cloud Run
gcloud run domain-mappings create \
    --service kuro-backend \
    --domain api.kuro.health \
    --region us-central1

# Get DNS records
gcloud run domain-mappings describe \
    --domain api.kuro.health \
    --region us-central1
\`\`\`

### Configure DNS

Add these records to your DNS provider:

\`\`\`
Type: CNAME
Name: api
Value: ghs.googlehosted.com
\`\`\`

SSL certificate will be automatically provisioned.

## 📊 Monitoring & Logging

### View Logs

\`\`\`bash
# Real-time logs
gcloud run logs tail kuro-backend --region us-central1

# Last 100 lines
gcloud run logs read kuro-backend --region us-central1 --limit 100

# Filter by severity
gcloud run logs read kuro-backend --region us-central1 --log-filter="severity>=ERROR"
\`\`\`

### Monitoring Dashboard

\`\`\`bash
# Open Cloud Console
gcloud run services describe kuro-backend --region us-central1
\`\`\`

Navigate to: Cloud Console → Cloud Run → kuro-backend → Metrics

### Setup Alerts

\`\`\`bash
# Create alert for high error rate
gcloud alpha monitoring policies create \
    --notification-channels=CHANNEL_ID \
    --display-name="KURO High Error Rate" \
    --condition-display-name="Error rate > 5%" \
    --condition-threshold-value=0.05 \
    --condition-threshold-duration=300s
\`\`\`

## 🔧 Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `AGORA_APP_ID` | Agora App ID | `eff881b13b22477bb7b57e744d2b76cc` |
| `AGORA_APP_CERTIFICATE` | App Certificate | `69523e9c1d664e7e985b4c5d9eaeaa25` |
| `AGORA_CUSTOMER_ID` | Customer ID for REST | `21ced137e0a9405682b37e9f5b86a80c` |
| `AGORA_CUSTOMER_SECRET` | Customer Secret | `3948036778b740f290b91f734808985f` |
| `AGORA_API_KEY` | API Key | `21ced137e0a9405682b37e9f5b86a80c` |
| `ENVIRONMENT` | Environment name | `production` |
| `LOG_LEVEL` | Logging level | `info` |
| `CORS_ORIGINS` | Allowed origins | `*` or `https://kuro.health` |

### Scaling Configuration

\`\`\`bash
# Update max instances
gcloud run services update kuro-backend \
    --max-instances 20 \
    --region us-central1

# Update min instances (for faster cold starts)
gcloud run services update kuro-backend \
    --min-instances 1 \
    --region us-central1

# Update resources
gcloud run services update kuro-backend \
    --memory 4Gi \
    --cpu 4 \
    --region us-central1
\`\`\`

## 🧪 Testing Deployment

### Health Check

\`\`\`bash
curl https://your-domain.com/api/health
\`\`\`

Expected response:
\`\`\`json
{
  "status": "healthy",
  "agora": "configured",
  "app_id": "eff881b13b22477bb7b57e744d2b76cc",
  "languages": 12
}
\`\`\`

### Test Agora Integration

\`\`\`bash
# Get token
curl -X POST https://your-domain.com/api/agora/token \
    -H "Content-Type: application/json" \
    -d '{"channel":"test","uid":"0"}'

# Start agent
curl -X POST https://your-domain.com/api/v1/agora/agent/start \
    -H "Content-Type: application/json" \
    -d '{"channel_name":"test","user_id":"user123","language":"en-IN"}'

# Check languages
curl https://your-domain.com/api/v1/agora/languages
\`\`\`

### Load Testing

\`\`\`bash
# Install Apache Bench
sudo apt-get install apache2-utils

# Run load test
ab -n 1000 -c 10 https://your-domain.com/api/health
\`\`\`

## 🐛 Troubleshooting

### Common Issues

#### 1. Container Won't Start

\`\`\`bash
# Check logs
docker logs kuro-backend

# Check environment
docker exec kuro-backend env

# Rebuild
docker-compose build --no-cache
\`\`\`

#### 2. Agora Connection Fails

\`\`\`bash
# Verify credentials
curl -X POST http://localhost:8080/api/v1/agora/token \
    -H "Content-Type: application/json" \
    -d '{"channel":"test","uid":"0"}'

# Check Agora Console for:
# - App ID is correct
# - App Certificate is enabled
# - REST API credentials are valid
# - Quota limits not exceeded
\`\`\`

#### 3. Database Connection Issues

\`\`\`bash
# Check Firebase credentials
# Verify service account has Firestore permissions
# Test connection:
python -c "import firebase_admin; firebase_admin.initialize_app()"
\`\`\`

#### 4. High Memory Usage

\`\`\`bash
# Check memory usage
docker stats kuro-backend

# Increase memory limit
docker run -m 4g kuro-backend
\`\`\`

### Debug Mode

\`\`\`bash
# Enable debug logging
docker run -e LOG_LEVEL=debug kuro-backend

# Or in .env
LOG_LEVEL=debug
\`\`\`

## 💰 Cost Optimization

### Cloud Run Pricing

- First 2 million requests/month: FREE
- After: $0.40 per million requests
- Memory: $0.0000025 per GB-second
- CPU: $0.00002400 per vCPU-second

### Optimization Tips

1. **Use min-instances=0** for development
2. **Set max-instances** to prevent runaway costs
3. **Use caching** (Redis) to reduce database calls
4. **Optimize Docker image** size
5. **Monitor usage** in Cloud Console

### Estimated Monthly Costs

| Usage | Requests/month | Cost |
|-------|----------------|------|
| Development | 100K | $0 (free tier) |
| Small | 1M | $0 (free tier) |
| Medium | 10M | $3.20 |
| Large | 100M | $39.20 |

## 📈 Performance Optimization

### 1. Enable CDN

\`\`\`bash
gcloud compute backend-services update kuro-backend \
    --enable-cdn \
    --global
\`\`\`

### 2. Configure Caching

\`\`\`python
# In FastAPI
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend

@app.on_event("startup")
async def startup():
    redis = aioredis.from_url("redis://localhost")
    FastAPICache.init(RedisBackend(redis), prefix="kuro-cache")
\`\`\`

### 3. Database Optimization

- Use Firestore indexes
- Implement pagination
- Cache frequent queries
- Use batch operations

## 🔄 Backup & Recovery

### Automated Backups

\`\`\`bash
# Enable Firestore backups
gcloud firestore backups schedules create \
    --database=kuro-health \
    --recurrence=daily \
    --retention=7d
\`\`\`

### Manual Backup

\`\`\`bash
# Export Firestore data
gcloud firestore export gs://kuro-backups/$(date +%Y%m%d)
\`\`\`

### Disaster Recovery

\`\`\`bash
# Restore from backup
gcloud firestore import gs://kuro-backups/20240115
\`\`\`

## 📞 Support & Resources

- **Documentation**: https://github.com/yourusername/kuro
- **Issues**: https://github.com/yourusername/kuro/issues
- **Agora Docs**: https://docs.agora.io/
- **Firebase Docs**: https://firebase.google.com/docs
- **Cloud Run Docs**: https://cloud.google.com/run/docs

## ✅ Deployment Checklist

- [ ] Environment variables configured
- [ ] Agora credentials verified
- [ ] Firebase project setup
- [ ] Docker image builds successfully
- [ ] Health check passes
- [ ] Agora integration tested
- [ ] SSL certificate configured
- [ ] Monitoring enabled
- [ ] Backups configured
- [ ] Documentation updated
- [ ] Team notified

## 🎉 Success!

Your KURO application is now deployed and ready to help elderly users manage their medications!

Next steps:
1. Test all features thoroughly
2. Monitor logs and metrics
3. Set up alerts
4. Share with users
5. Gather feedback
