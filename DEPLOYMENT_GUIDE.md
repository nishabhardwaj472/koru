# 🏥 KURO Deployment Guide

Complete guide for deploying KURO medication reminder system to production.

## 📋 Prerequisites

### Required Tools
- Docker & Docker Compose
- Google Cloud SDK (gcloud)
- Git
- Python 3.11+

### Required Accounts
- Google Cloud Platform account
- Agora.io account
- Firebase project

### Required Credentials
- Agora App ID, App Certificate, Customer ID, Customer Secret, API Key
- Firebase project credentials
- Google Cloud service account key

## 🚀 Deployment Options

### Option 1: Local Docker Deployment

Perfect for development and testing.

#### Step 1: Clone Repository
\`\`\`bash
git clone https://github.com/yourusername/kuro.git
cd kuro
\`\`\`

#### Step 2: Configure Environment
\`\`\`bash
cp backend/.env.example .env
# Edit .env with your credentials
nano .env
\`\`\`

Required variables:
\`\`\`env
AGORA_APP_ID=your_app_id
AGORA_APP_CERTIFICATE=your_certificate
AGORA_CUSTOMER_ID=your_customer_id
AGORA_CUSTOMER_SECRET=your_secret
AGORA_API_KEY=your_api_key

FIREBASE_PROJECT_ID=your_project
FIREBASE_PRIVATE_KEY=your_key
FIREBASE_CLIENT_EMAIL=your_email

GOOGLE_CLOUD_PROJECT=your_project
\`\`\`

#### Step 3: Deploy
\`\`\`bash
./deploy.sh
\`\`\`

The application will be available at:
- Backend API: http://localhost:8080
- API Docs: http://localhost:8080/docs
- Health Check: http://localhost:8080/api/health

#### Step 4: Verify Deployment
\`\`\`bash
curl http://localhost:8080/api/health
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

### Option 2: Google Cloud Platform Deployment

Production-ready deployment with auto-scaling.

#### Step 1: Setup GCP Project
\`\`\`bash
# Install gcloud CLI
# https://cloud.google.com/sdk/docs/install

# Login
gcloud auth login

# Create project
gcloud projects create kuro-health --name="KURO Health"

# Set project
gcloud config set project kuro-health

# Enable billing
# https://console.cloud.google.com/billing
\`\`\`

#### Step 2: Configure Secrets
\`\`\`bash
# Create .env file with your credentials
cp backend/.env.example .env
nano .env
\`\`\`

#### Step 3: Deploy to Cloud Run
\`\`\`bash
./deploy-gcp.sh
\`\`\`

This script will:
1. Enable required GCP APIs
2. Create secrets in Secret Manager
3. Build Docker image
4. Deploy to Cloud Run
5. Configure auto-scaling

#### Step 4: Configure Custom Domain (Optional)
\`\`\`bash
# Map custom domain
gcloud run domain-mappings create \
    --service kuro-backend \
    --domain kuro.health \
    --region us-central1
\`\`\`

#### Step 5: Setup SSL Certificate
\`\`\`bash
# Cloud Run automatically provisions SSL certificates
# for custom domains
\`\`\`

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `AGORA_APP_ID` | Agora App ID from console | Yes |
| `AGORA_APP_CERTIFICATE` | Agora App Certificate | Yes |
| `AGORA_CUSTOMER_ID` | Agora Customer ID for REST API | Yes |
| `AGORA_CUSTOMER_SECRET` | Agora Customer Secret | Yes |
| `AGORA_API_KEY` | Agora API Key | Yes |
| `FIREBASE_PROJECT_ID` | Firebase project ID | Yes |
| `FIREBASE_PRIVATE_KEY` | Firebase service account key | Yes |
| `FIREBASE_CLIENT_EMAIL` | Firebase service account email | Yes |
| `GOOGLE_CLOUD_PROJECT` | GCP project ID | Yes |
| `ENVIRONMENT` | production/staging/development | No |
| `LOG_LEVEL` | debug/info/warning/error | No |
| `CORS_ORIGINS` | Allowed CORS origins | No |

### Agora Console Setup

1. Go to [Agora Console](https://console.agora.io/)
2. Create a new project
3. Enable "App Certificate" in project settings
4. Copy App ID and App Certificate
5. Go to RESTful API → Create API Key
6. Copy Customer ID, Customer Secret, and API Key
7. Configure webhook URL: `https://your-domain.com/api/v1/agora/webhook`

### Firebase Setup

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project
3. Enable Firestore Database
4. Enable Authentication
5. Enable Cloud Messaging
6. Download service account key
7. Add key to `.env` file

## 📊 Monitoring

### Health Checks

\`\`\`bash
# Check backend health
curl https://your-domain.com/api/health

# Check Agora integration
curl https://your-domain.com/api/v1/agora/languages
\`\`\`

### View Logs

#### Docker
\`\`\`bash
docker-compose logs -f kuro-backend
\`\`\`

#### GCP Cloud Run
\`\`\`bash
gcloud run logs read kuro-backend --region=us-central1 --limit=50
\`\`\`

### Monitoring Dashboard

Access GCP monitoring:
\`\`\`bash
gcloud monitoring dashboards list
\`\`\`

## 🔒 Security

### SSL/TLS
- Cloud Run: Automatic SSL certificates
- Docker: Configure nginx with Let's Encrypt

### Secrets Management
- Use GCP Secret Manager (production)
- Never commit `.env` to git
- Rotate secrets regularly

### Rate Limiting
- Configured in `nginx.conf`
- API: 10 requests/second
- Token endpoint: 1 request/second

### Webhook Security
- HMAC signature validation
- IP whitelisting (optional)

## 🐛 Troubleshooting

### Container Won't Start
\`\`\`bash
# Check logs
docker-compose logs kuro-backend

# Check environment variables
docker-compose config

# Rebuild
docker-compose build --no-cache
\`\`\`

### Health Check Fails
\`\`\`bash
# Check if port is accessible
curl -v http://localhost:8080/api/health

# Check container status
docker ps

# Check logs
docker logs kuro-backend
\`\`\`

### Agora Connection Issues
\`\`\`bash
# Verify credentials
curl -X POST http://localhost:8080/api/v1/agora/token \
  -H "Content-Type: application/json" \
  -d '{"channel":"test","uid":"0"}'

# Check Agora console for quota limits
\`\`\`

### Database Connection Issues
\`\`\`bash
# Check Firebase credentials
# Verify service account has Firestore permissions
# Check network connectivity
\`\`\`

## 📈 Scaling

### Docker Compose
\`\`\`yaml
# In docker-compose.yml
services:
  kuro-backend:
    deploy:
      replicas: 3
      resources:
        limits:
          cpus: '2'
          memory: 2G
\`\`\`

### Cloud Run
\`\`\`bash
# Update max instances
gcloud run services update kuro-backend \
    --max-instances=20 \
    --region=us-central1

# Update resources
gcloud run services update kuro-backend \
    --memory=4Gi \
    --cpu=4 \
    --region=us-central1
\`\`\`

## 🔄 CI/CD

### GitHub Actions

Create `.github/workflows/deploy.yml`:
\`\`\`yaml
name: Deploy to GCP

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Setup Cloud SDK
        uses: google-github-actions/setup-gcloud@v0
        with:
          service_account_key: ${{ secrets.GCP_SA_KEY }}
          project_id: ${{ secrets.GCP_PROJECT_ID }}
      
      - name: Deploy
        run: |
          gcloud builds submit --config cloudbuild.yaml
\`\`\`

## 📞 Support

- Documentation: https://github.com/yourusername/kuro
- Issues: https://github.com/yourusername/kuro/issues
- Email: support@kuro.health

## 📝 License

MIT License - see LICENSE file for details
