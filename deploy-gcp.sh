#!/bin/bash

# KURO Google Cloud Platform Deployment Script

set -e

echo "🏥 KURO GCP Deployment"
echo "======================"

# Check if gcloud is installed
if ! command -v gcloud &> /dev/null; then
    echo "❌ Error: gcloud CLI not found"
    echo "Install from: https://cloud.google.com/sdk/docs/install"
    exit 1
fi

# Get project ID
PROJECT_ID=$(gcloud config get-value project)
if [ -z "$PROJECT_ID" ]; then
    echo "❌ Error: No GCP project selected"
    echo "Run: gcloud config set project YOUR_PROJECT_ID"
    exit 1
fi

echo "📦 Project: $PROJECT_ID"

# Enable required APIs
echo "🔧 Enabling required APIs..."
gcloud services enable \
    cloudbuild.googleapis.com \
    run.googleapis.com \
    containerregistry.googleapis.com \
    secretmanager.googleapis.com \
    firestore.googleapis.com \
    storage.googleapis.com

# Create secrets in Secret Manager
echo "🔐 Creating secrets..."
if [ -f .env ]; then
    source .env
    
    # Create secrets (ignore errors if they already exist)
    echo "$AGORA_APP_ID" | gcloud secrets create agora-app-id --data-file=- 2>/dev/null || true
    echo "$AGORA_APP_CERTIFICATE" | gcloud secrets create agora-app-certificate --data-file=- 2>/dev/null || true
    echo "$AGORA_CUSTOMER_ID" | gcloud secrets create agora-customer-id --data-file=- 2>/dev/null || true
    echo "$AGORA_CUSTOMER_SECRET" | gcloud secrets create agora-customer-secret --data-file=- 2>/dev/null || true
    echo "$AGORA_API_KEY" | gcloud secrets create agora-api-key --data-file=- 2>/dev/null || true
    
    echo "✅ Secrets created/updated"
else
    echo "⚠️  Warning: .env file not found, skipping secret creation"
fi

# Build and deploy using Cloud Build
echo "🚀 Building and deploying..."
gcloud builds submit --config cloudbuild.yaml

# Get the service URL
SERVICE_URL=$(gcloud run services describe kuro-backend --region=us-central1 --format='value(status.url)')

echo ""
echo "✅ Deployment complete!"
echo "🌐 Service URL: $SERVICE_URL"
echo "🏥 Health check: $SERVICE_URL/api/health"
echo ""
echo "📊 View logs:"
echo "gcloud run logs read kuro-backend --region=us-central1"
echo ""
echo "🔍 View service:"
echo "gcloud run services describe kuro-backend --region=us-central1"
