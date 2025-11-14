#!/bin/bash

# KURO Deployment Script
# This script deploys KURO to production

set -e

echo "🏥 KURO Deployment Script"
echo "=========================="

# Check if .env file exists
if [ ! -f .env ]; then
    echo "❌ Error: .env file not found"
    echo "Please create .env file with required environment variables"
    echo "See .env.example for reference"
    exit 1
fi

# Load environment variables
source .env

# Check required variables
required_vars=(
    "AGORA_APP_ID"
    "AGORA_APP_CERTIFICATE"
    "AGORA_CUSTOMER_ID"
    "AGORA_CUSTOMER_SECRET"
    "AGORA_API_KEY"
)

for var in "${required_vars[@]}"; do
    if [ -z "${!var}" ]; then
        echo "❌ Error: $var is not set in .env"
        exit 1
    fi
done

echo "✅ Environment variables validated"

# Build Docker images
echo "🔨 Building Docker images..."
docker-compose build

# Stop existing containers
echo "🛑 Stopping existing containers..."
docker-compose down

# Start new containers
echo "🚀 Starting new containers..."
docker-compose up -d

# Wait for services to be healthy
echo "⏳ Waiting for services to be healthy..."
sleep 10

# Check health
echo "🏥 Checking health..."
if curl -f http://localhost:8080/api/health > /dev/null 2>&1; then
    echo "✅ Backend is healthy"
else
    echo "❌ Backend health check failed"
    docker-compose logs kuro-backend
    exit 1
fi

# Show logs
echo "📋 Showing logs (Ctrl+C to exit)..."
docker-compose logs -f
