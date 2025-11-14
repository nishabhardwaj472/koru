# 🚀 How to Run SwasthAI Locally

## 🎯 Quick Demo (No Installation Required)

**Want to see the API in action right now?** Run this single command:

\`\`\`bash
python3 demo_backend.py
\`\`\`

This will start a demo server at http://localhost:8000 with:
- ✅ Mock API endpoints
- ✅ Sample user and medication data  
- ✅ Interactive web interface
- ✅ No dependencies required!

The browser will open automatically, or visit: http://localhost:8000

### Test the Demo API

\`\`\`bash
# Health check
curl http://localhost:8000/health

# Get users
curl http://localhost:8000/api/v1/users

# Get medications for user
curl http://localhost:8000/api/v1/medications/user_123

# Test voice query
curl -X POST http://localhost:8000/api/v1/voice/query \
  -H "Content-Type: application/json" \
  -d '{"text": "What are my medications?"}'
\`\`\`

---

## 🔧 Full Development Setup

### Prerequisites Check

Run this to see what you need:

\`\`\`bash
python3 test_setup.py
\`\`\`

### Required Software

1. **Python 3.9+** - [Download here](https://python.org/downloads)
2. **Flutter 3.10+** - [Install guide](https://flutter.dev/docs/get-started/install)
3. **Git** - [Download here](https://git-scm.com/downloads)

### Option 1: Automated Setup

\`\`\`bash
# Run the automated setup script
chmod +x start_local.sh
./start_local.sh
\`\`\`

This script will:
- ✅ Set up Python virtual environment
- ✅ Install backend dependencies
- ✅ Start FastAPI server
- ✅ Install Flutter dependencies  
- ✅ Launch Flutter app

### Option 2: Manual Setup

#### Backend Setup

1. **Install Python dependencies**
   \`\`\`bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements-simple.txt
   \`\`\`

2. **Start the backend**
   \`\`\`bash
   python3 -m app.main_simple
   \`\`\`

   Available at:
   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs

#### Frontend Setup

1. **Install Flutter dependencies**
   \`\`\`bash
   cd frontend
   cp pubspec-simple.yaml pubspec.yaml  # Use simplified dependencies
   flutter pub get
   \`\`\`

2. **Run the Flutter app**
   \`\`\`bash
   flutter run
   \`\`\`

   Choose your target device (Android emulator, iOS simulator, or web).

---

## 🌐 What You'll See

### Backend API (http://localhost:8000)

The backend provides these endpoints:

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| GET | `/api/v1/users/` | List all users |
| POST | `/api/v1/users/` | Create new user |
| GET | `/api/v1/medications/{user_id}` | Get user medications |
| POST | `/api/v1/prescriptions/upload` | Upload prescription |
| POST | `/api/v1/voice/query` | Process voice command |
| GET | `/api/v1/adherence/{user_id}` | Get adherence report |

### Flutter App Features

- 📱 **Elderly-friendly UI** with large fonts
- 🎨 **High contrast theme** for better visibility
- 💊 **Medication overview** on home screen
- 🔊 **Voice interface** (mock implementation)
- 📊 **Mock data** showing sample medications

---

## 🧪 Testing the System

### API Testing

\`\`\`bash
# Test user creation
curl -X POST "http://localhost:8000/api/v1/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "test_user",
    "name": "Test User", 
    "email": "test@example.com"
  }'

# Test prescription upload
curl -X POST "http://localhost:8000/api/v1/prescriptions/upload" \
  -H "Content-Type: application/json" \
  -d '{}'

# Test voice query
curl -X POST "http://localhost:8000/api/v1/voice/query" \
  -H "Content-Type: application/json" \
  -d '{"text": "Show me my medications"}'
\`\`\`

### Flutter App Testing

1. **Home Screen**: Shows welcome message and medication overview
2. **Mock Data**: Displays sample medications (Metformin, Lisinopril)
3. **Navigation**: Test buttons and navigation flow
4. **Responsive Design**: Try different screen sizes

---

## 🔍 Current Implementation Status

### ✅ Working Features

**Backend:**
- FastAPI server with CORS
- RESTful API endpoints
- Mock data responses
- Interactive documentation
- Health monitoring

**Frontend:**
- Flutter app structure
- Elderly-friendly theme
- State management (Provider)
- Mock medication display
- Responsive home screen

### 🚧 Mock/Placeholder Features

- Firebase authentication (uses mock data)
- OCR prescription scanning (returns mock results)
- Voice recognition (echoes input text)
- Family notifications (mock responses)
- Real-time reminders (placeholder)

---

## 🛠️ Development Workflow

### Making Changes

1. **Backend changes**: Edit files in `backend/app/`, server auto-reloads
2. **Frontend changes**: Edit files in `frontend/lib/`, Flutter hot reloads
3. **API testing**: Use http://localhost:8000/docs for interactive testing

### Adding New Features

1. **Backend**: Add new endpoints in `backend/app/api/v1/endpoints/`
2. **Frontend**: Add new screens in `frontend/lib/screens/`
3. **Models**: Update data models in both `backend/app/models/` and `frontend/lib/models/`

---

## 🚨 Troubleshooting

### Common Issues

**Port 8000 already in use:**
\`\`\`bash
# Kill existing process
lsof -ti:8000 | xargs kill -9

# Or use different port
python3 -m app.main_simple --port 8001
\`\`\`

**Flutter device not found:**
\`\`\`bash
# List available devices
flutter devices

# Run on web browser
flutter run -d chrome

# Run on Android emulator
flutter emulators --launch <emulator_name>
\`\`\`

**Python dependencies fail:**
\`\`\`bash
# Upgrade pip
pip install --upgrade pip

# Use system Python
python3 -m pip install -r requirements-simple.txt
\`\`\`

### Getting Help

1. Check console output for error messages
2. Verify prerequisites with `python3 test_setup.py`
3. Try the demo version: `python3 demo_backend.py`
4. Check Flutter doctor: `flutter doctor`

---

## 🎯 Next Steps

Once you have the local environment running:

1. **Explore the API** at http://localhost:8000/docs
2. **Test Flutter app** features and navigation
3. **Modify code** and see changes in real-time
4. **Add Firebase** for production features (see README.md)
5. **Implement tasks** from the specification

### Production Setup

For full production features:
- Set up Firebase project
- Configure Google Cloud services  
- Use complete dependency files
- Follow main README.md for deployment

---

## 📞 Support

Having issues? Try these steps:

1. ✅ Run `python3 test_setup.py` to check setup
2. ✅ Try the demo: `python3 demo_backend.py`
3. ✅ Check troubleshooting section above
4. ✅ Verify all prerequisites are installed

**Happy coding!** 🎉
