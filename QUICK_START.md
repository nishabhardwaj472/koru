# 🚀 Quick Start Guide - SwasthAI Local Development

This guide will help you run SwasthAI locally for development and testing.

## Prerequisites

Before you start, make sure you have:

- **Python 3.9+** installed
- **Flutter SDK 3.10+** installed
- **Git** installed
- A code editor (VS Code recommended)

### Check Prerequisites

\`\`\`bash
# Check Python version
python3 --version

# Check Flutter version
flutter --version

# Check if Flutter doctor passes
flutter doctor
\`\`\`

## Option 1: Quick Start (Recommended)

### 1. Run the Startup Script

\`\`\`bash
# Make the script executable and run it
chmod +x start_local.sh
./start_local.sh
\`\`\`

This script will:
- Set up the Python virtual environment
- Install backend dependencies
- Start the FastAPI backend server
- Install Flutter dependencies
- Launch the Flutter app

## Option 2: Manual Setup

### Backend Setup

1. **Navigate to backend directory**
   \`\`\`bash
   cd backend
   \`\`\`

2. **Create virtual environment**
   \`\`\`bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   \`\`\`

3. **Install dependencies**
   \`\`\`bash
   pip install -r requirements-simple.txt
   \`\`\`

4. **Start the backend server**
   \`\`\`bash
   python3 -m app.main_simple
   \`\`\`

   The backend will be available at:
   - **API**: http://localhost:8000
   - **Documentation**: http://localhost:8000/docs
   - **Health Check**: http://localhost:8000/health

### Frontend Setup

1. **Open a new terminal and navigate to frontend directory**
   \`\`\`bash
   cd frontend
   \`\`\`

2. **Use simplified dependencies (optional)**
   \`\`\`bash
   cp pubspec-simple.yaml pubspec.yaml
   \`\`\`

3. **Install Flutter dependencies**
   \`\`\`bash
   flutter pub get
   \`\`\`

4. **Start the Flutter app**
   \`\`\`bash
   flutter run
   \`\`\`

   Choose your target device when prompted.

## What You'll See

### Backend (http://localhost:8000)

The backend provides a REST API with the following endpoints:

- `GET /` - Welcome message
- `GET /health` - Health check
- `GET /api/v1/users/` - List users
- `POST /api/v1/users/` - Create user
- `GET /api/v1/medications/{user_id}` - Get user medications
- `POST /api/v1/prescriptions/upload` - Upload prescription (mock)
- `POST /api/v1/voice/query` - Voice query (mock)
- `GET /api/v1/adherence/{user_id}` - Adherence report (mock)

### Frontend (Flutter App)

The Flutter app includes:

- **Elderly-friendly UI** with large fonts and high contrast
- **Home screen** with medication overview
- **Mock data** showing sample medications
- **Provider-based state management**
- **Responsive design** for different screen sizes

## Testing the API

You can test the API using the interactive documentation at http://localhost:8000/docs or with curl:

\`\`\`bash
# Health check
curl http://localhost:8000/health

# Create a user
curl -X POST "http://localhost:8000/api/v1/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "user_123",
    "name": "John Doe",
    "email": "john@example.com"
  }'

# Get medications for user
curl http://localhost:8000/api/v1/medications/user_123

# Test voice query
curl -X POST "http://localhost:8000/api/v1/voice/query" \
  -H "Content-Type: application/json" \
  -d '{"text": "What are my medications?"}'
\`\`\`

## Development Features

### Current Implementation

✅ **Backend**
- FastAPI server with CORS enabled
- RESTful API endpoints
- Mock data for testing
- Interactive API documentation
- Health monitoring

✅ **Frontend**
- Flutter app with Material Design 3
- Elderly-friendly theme and typography
- State management with Provider
- Mock medication data
- Responsive home screen

### Mock Data

The app currently uses mock data to demonstrate functionality:

- **Sample medications**: Metformin, Lisinopril
- **Mock API responses** for all endpoints
- **Simulated network delays** for realistic testing

## Troubleshooting

### Backend Issues

**Port 8000 already in use:**
\`\`\`bash
# Kill process using port 8000
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn app.main_simple:app --port 8001
\`\`\`

**Python dependencies issues:**
\`\`\`bash
# Upgrade pip
pip install --upgrade pip

# Clear pip cache
pip cache purge

# Reinstall dependencies
pip install -r requirements-simple.txt --force-reinstall
\`\`\`

### Frontend Issues

**Flutter dependencies issues:**
\`\`\`bash
# Clean Flutter cache
flutter clean
flutter pub get

# Reset Flutter
flutter doctor --android-licenses  # Accept Android licenses
flutter doctor  # Check for issues
\`\`\`

**Device not detected:**
\`\`\`bash
# List available devices
flutter devices

# Run on web (if available)
flutter run -d chrome

# Run on specific device
flutter run -d <device-id>
\`\`\`

## Next Steps

Once you have the local environment running:

1. **Explore the API** at http://localhost:8000/docs
2. **Test the Flutter app** on your device/emulator
3. **Modify the code** and see hot reload in action
4. **Add Firebase** for production features (see main README.md)
5. **Implement additional features** from the task list

## Production Setup

For production deployment with full features:

1. Set up Firebase project
2. Configure Google Cloud services
3. Use the full `pubspec.yaml` and `requirements.txt`
4. Follow the main README.md for complete setup

## Support

If you encounter issues:

1. Check the troubleshooting section above
2. Ensure all prerequisites are installed
3. Check the console output for error messages
4. Refer to the main README.md for detailed setup

Happy coding! 🎉
