#!/bin/bash

echo "🚀 Starting SwasthAI Local Development Environment"
echo "=================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.9+ first."
    exit 1
fi

# Check if Flutter is installed
if ! command -v flutter &> /dev/null; then
    echo "❌ Flutter is not installed. Please install Flutter first."
    echo "   Visit: https://flutter.dev/docs/get-started/install"
    exit 1
fi

echo "✅ Prerequisites check passed"
echo ""

# Start Backend
echo "🔧 Setting up Backend..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements-simple.txt

echo "🚀 Starting Backend Server..."
echo "Backend will be available at: http://localhost:8000"
echo "API Documentation: http://localhost:8000/docs"
echo ""

# Start backend in background
python3 -m app.main_simple &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Check if backend is running
if curl -s http://localhost:8000/health > /dev/null; then
    echo "✅ Backend is running successfully!"
else
    echo "❌ Backend failed to start"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo ""
echo "🔧 Setting up Frontend..."
cd ../frontend

# Use simplified pubspec for local development
if [ -f "pubspec-simple.yaml" ]; then
    cp pubspec-simple.yaml pubspec.yaml
fi

# Get Flutter dependencies
echo "Installing Flutter dependencies..."
flutter pub get

echo ""
echo "🚀 Starting Flutter App..."
echo "Flutter app will be available on your connected device/emulator"
echo ""

# Start Flutter app
flutter run

# Cleanup when script exits
cleanup() {
    echo ""
    echo "🛑 Shutting down services..."
    kill $BACKEND_PID 2>/dev/null
    echo "✅ Services stopped"
}

trap cleanup EXIT
