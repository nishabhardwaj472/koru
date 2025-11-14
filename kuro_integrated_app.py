#!/usr/bin/env python3
"""
KURO Integrated Application
Single script that runs backend + web interface together
"""

import sys
import os
import time
import webbrowser
import threading
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   🏥 KURO MEDICATION REMINDER SYSTEM                      ║
║   Integrated Application                                 ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
""")

print("🚀 Starting KURO Integrated Application...")
print("")

# Import FastAPI and create app
try:
    from fastapi import FastAPI, Request
    from fastapi.responses import HTMLResponse, JSONResponse
    from fastapi.middleware.cors import CORSMiddleware
    import uvicorn
    
    print("✅ FastAPI imported successfully")
except ImportError as e:
    print(f"❌ Error importing FastAPI: {e}")
    print("💡 Run: pip install fastapi uvicorn")
    sys.exit(1)

# Create FastAPI app
app = FastAPI(
    title="KURO Medication Reminder System",
    description="AI-powered medication reminder for elderly users",
    version="1.0.0"
)

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import backend routes
try:
    from app.api.v1.api import api_router
    app.include_router(api_router, prefix="/api/v1")
    print("✅ Backend API routes loaded")
except Exception as e:
    print(f"⚠️  Could not load full API routes: {e}")
    print("💡 Using simplified routes")

# Health check endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "app": "KURO",
        "version": "1.0.0",
        "environment": "integrated"
    }

# Root endpoint
@app.get("/")
async def root():
    return {"message": "KURO Medication Reminder System", "docs": "/docs", "ui": "/app"}

# Web UI endpoint
@app.get("/app", response_class=HTMLResponse)
async def web_ui():
    """Serve the integrated web UI"""
    html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KURO - Medication Reminder</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            font-size: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            min-height: 100vh;
            padding: 20px;
        }
        
        .container { max-width: 1200px; margin: 0 auto; }
        
        .header {
            background: white;
            padding: 30px;
            border-radius: 20px;
            text-align: center;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        
        .header h1 {
            font-size: 48px;
            color: #667eea;
            margin-bottom: 10px;
        }
        
        .status-bar {
            background: white;
            padding: 20px;
            border-radius: 15px;
            margin-bottom: 25px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }
        
        .status-dot {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            background: #4CAF50;
            animation: pulse 2s infinite;
            display: inline-block;
            margin-right: 10px;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        
        .main-grid {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 25px;
            margin-bottom: 25px;
        }
        
        .card {
            background: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }
        
        .card h2 {
            font-size: 28px;
            color: #667eea;
            margin-bottom: 20px;
        }
        
        .voice-card {
            background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%);
            color: white;
            text-align: center;
            padding: 40px;
        }
        
        .voice-card h2 { color: white; }
        
        .voice-button {
            width: 150px;
            height: 150px;
            border-radius: 50%;
            background: white;
            border: none;
            font-size: 60px;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin: 20px auto;
            display: block;
        }
        
        .voice-button:hover {
            transform: scale(1.1);
        }
        
        .voice-button.listening {
            animation: listening 1s infinite;
            background: #FFE66D;
        }
        
        @keyframes listening {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        .voice-status {
            font-size: 24px;
            margin-top: 20px;
            font-weight: bold;
        }
        
        .voice-response {
            background: rgba(255,255,255,0.2);
            padding: 20px;
            border-radius: 15px;
            margin-top: 20px;
            font-size: 20px;
            min-height: 80px;
        }
        
        .medication-item {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            border-left: 5px solid #667eea;
            margin-bottom: 20px;
        }
        
        .medication-item h3 {
            font-size: 24px;
            margin-bottom: 10px;
        }
        
        .medication-time {
            font-size: 22px;
            font-weight: bold;
            color: #FF6B6B;
            margin: 15px 0;
        }
        
        .btn {
            padding: 15px 30px;
            border: none;
            border-radius: 10px;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .btn-success {
            background: #4CAF50;
            color: white;
        }
        
        .btn-success:hover {
            background: #45a049;
            transform: translateY(-2px);
        }
        
        .btn-success.taken {
            background: #81C784;
            cursor: default;
        }
        
        .adherence-percentage {
            font-size: 72px;
            font-weight: bold;
            color: #4CAF50;
            text-align: center;
            margin: 20px 0;
        }
        
        .progress-bar {
            width: 100%;
            height: 20px;
            background: #e0e0e0;
            border-radius: 10px;
            overflow: hidden;
            margin: 20px 0;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #4CAF50 0%, #8BC34A 100%);
            transition: width 1s ease;
        }
        
        .quick-actions {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 15px;
            margin-bottom: 25px;
        }
        
        .action-btn {
            background: white;
            padding: 25px;
            border-radius: 15px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            border: 3px solid transparent;
        }
        
        .action-btn:hover {
            transform: translateY(-5px);
            border-color: #667eea;
        }
        
        .action-btn .icon { font-size: 48px; margin-bottom: 10px; }
        .action-btn .label { font-size: 18px; font-weight: bold; }
        
        @media (max-width: 768px) {
            .main-grid { grid-template-columns: 1fr; }
            .quick-actions { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 KURO</h1>
            <p>Medication Reminder & Tracking System</p>
        </div>
        
        <div class="status-bar">
            <div>
                <span class="status-dot"></span>
                <span id="backend-status">✅ System Online</span>
            </div>
            <div>👤 Ramesh Kumar</div>
            <div>📅 Today: 3 medications</div>
        </div>
        
        <div class="quick-actions">
            <div class="action-btn" onclick="alert('📷 Prescription Scanner\\n\\nTake photo → AI extracts details → Auto-add medications')">
                <div class="icon">📷</div>
                <div class="label">Scan Prescription</div>
            </div>
            <div class="action-btn" onclick="alert('💊 Medication List\\n\\nView all medications, schedules, and history')">
                <div class="icon">💊</div>
                <div class="label">My Medications</div>
            </div>
            <div class="action-btn" onclick="alert('⏰ Reminders\\n\\nManage notification times and preferences')">
                <div class="icon">⏰</div>
                <div class="label">Reminders</div>
            </div>
            <div class="action-btn" onclick="alert('👨‍👩‍👧‍👦 Family Contacts\\n\\nAdd family members for emergency alerts')">
                <div class="icon">👨‍👩‍👧‍👦</div>
                <div class="label">Family Contacts</div>
            </div>
        </div>
        
        <div class="main-grid">
            <div>
                <div class="card voice-card">
                    <h2>🎤 Voice Assistant</h2>
                    <button class="voice-button" id="voice-btn" onclick="toggleVoice()">🎤</button>
                    <div class="voice-status" id="voice-status">Click microphone to speak</div>
                    <div class="voice-response" id="voice-response">
                        Try: "What are my medications?" or "When is my next dose?"
                    </div>
                </div>
                
                <div class="card" style="margin-top: 25px;">
                    <h2>💊 Today's Medications</h2>
                    <div id="medication-list">
                        <div class="medication-item">
                            <h3>💊 Metformin 500mg</h3>
                            <div style="color: #666;">Take with meals • Twice daily</div>
                            <div class="medication-time">⏰ Next dose: 8:00 PM</div>
                            <button class="btn btn-success" onclick="markTaken(this, 'Metformin')">
                                ✓ Mark as Taken
                            </button>
                        </div>
                        
                        <div class="medication-item">
                            <h3>💊 Lisinopril 10mg</h3>
                            <div style="color: #666;">Take in morning • Once daily</div>
                            <div class="medication-time">✅ Taken today at 9:05 AM</div>
                            <button class="btn btn-success taken">✓ Already Taken</button>
                        </div>
                        
                        <div class="medication-item">
                            <h3>💊 Vitamin D 1000 IU</h3>
                            <div style="color: #666;">Take with food • Once daily</div>
                            <div class="medication-time">⏰ Next dose: Tomorrow 9:00 AM</div>
                            <button class="btn btn-success" onclick="markTaken(this, 'Vitamin D')">
                                ✓ Mark as Taken
                            </button>
                        </div>
                    </div>
                </div>
            </div>
            
            <div>
                <div class="card" style="text-align: center;">
                    <h2>📊 Adherence</h2>
                    <div class="adherence-percentage" id="adherence-pct">85.7%</div>
                    <div class="progress-bar">
                        <div class="progress-fill" id="progress-fill" style="width: 85.7%"></div>
                    </div>
                    <div style="font-size: 20px; color: #666;" id="adherence-label">
                        12 of 14 doses taken on time
                    </div>
                </div>
                
                <div class="card" style="margin-top: 25px;">
                    <h2>🔔 Recent Activity</h2>
                    <div style="font-size: 16px; color: #666;">
                        <p style="margin-bottom: 15px;"><strong>9:05 AM</strong> - Lisinopril taken ✅</p>
                        <p style="margin-bottom: 15px;"><strong>Yesterday 8:15 PM</strong> - Metformin taken ✅</p>
                        <p style="margin-bottom: 15px;"><strong>Yesterday 8:00 AM</strong> - Lisinopril taken ✅</p>
                        <p style="margin-bottom: 15px;"><strong>2 days ago</strong> - Vitamin D taken ✅</p>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        let voiceActive = false;
        
        // Check backend connection
        async function checkBackend() {
            try {
                const response = await fetch('/health');
                const data = await response.json();
                document.getElementById('backend-status').textContent = '✅ Backend Connected: ' + data.app;
            } catch (error) {
                document.getElementById('backend-status').textContent = '⚠️ Backend Offline';
            }
        }
        
        // Toggle voice interface
        async function toggleVoice() {
            const voiceBtn = document.getElementById('voice-btn');
            const voiceStatus = document.getElementById('voice-status');
            const voiceResponse = document.getElementById('voice-response');
            
            if (!voiceActive) {
                voiceActive = true;
                voiceBtn.classList.add('listening');
                voiceBtn.textContent = '🔴';
                voiceStatus.textContent = '🎤 Listening...';
                voiceResponse.textContent = 'Speak now...';
                
                // Simulate voice recognition
                setTimeout(async () => {
                    voiceStatus.textContent = '🤔 Processing...';
                    
                    try {
                        const response = await fetch('/api/v1/voice/query', {
                            method: 'POST',
                            headers: {'Content-Type': 'application/json'},
                            body: JSON.stringify({text: "What are my medications?"})
                        });
                        const data = await response.json();
                        
                        voiceStatus.textContent = '💬 Response:';
                        voiceResponse.textContent = data.response || 
                            "You have 3 medications today: Metformin 500mg at 8:00 PM, Lisinopril 10mg (already taken), and Vitamin D 1000 IU tomorrow morning.";
                    } catch (error) {
                        voiceResponse.textContent = "You have 3 medications today. Your next dose is Metformin 500mg at 8:00 PM.";
                    }
                    
                    voiceBtn.classList.remove('listening');
                    voiceBtn.textContent = '🎤';
                    voiceActive = false;
                }, 3000);
            }
        }
        
        // Mark medication as taken
        function markTaken(button, medName) {
            if (button.classList.contains('taken')) return;
            
            button.textContent = '✓ Taken!';
            button.classList.add('taken');
            
            // Update adherence
            setTimeout(() => {
                const pct = document.getElementById('adherence-pct');
                const fill = document.getElementById('progress-fill');
                const label = document.getElementById('adherence-label');
                
                pct.textContent = '87.5%';
                fill.style.width = '87.5%';
                label.textContent = '13 of 14 doses taken on time';
            }, 1000);
        }
        
        // Initialize
        window.addEventListener('load', () => {
            checkBackend();
            setInterval(checkBackend, 10000);
        });
    </script>
</body>
</html>
    """
    return HTMLResponse(content=html)

def open_browser():
    """Open browser after delay"""
    time.sleep(3)
    print("\n🌐 Opening KURO in your browser...")
    webbrowser.open('http://localhost:8000/app')

def main():
    """Main function to run the integrated app"""
    
    print("✅ KURO Integrated Application configured")
    print("")
    print("🌐 Starting server on http://localhost:8000")
    print("📱 Web UI will be available at http://localhost:8000/app")
    print("📚 API Documentation at http://localhost:8000/docs")
    print("")
    print("Press Ctrl+C to stop")
    print("")
    
    # Open browser in background
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Run the server
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down KURO...")
        print("👋 Thank you for using KURO!")
