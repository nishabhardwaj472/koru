#!/usr/bin/env python3
"""
KURO Complete Application - Simple Standalone Version
"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import webbrowser
import threading
import time

app = FastAPI(title="KURO Medication Reminder System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "KURO is running", "ui": "/ui", "docs": "/docs"}

@app.get("/health")
async def health():
    return {"status": "healthy", "app": "KURO", "version": "1.0.0"}

@app.get("/ui", response_class=HTMLResponse)
async def ui():
    return """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KURO - Medication Reminder</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1200px; margin: 0 auto; }
        .header {
            background: white;
            padding: 40px;
            border-radius: 20px;
            text-align: center;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        .header h1 {
            font-size: 56px;
            color: #667eea;
            margin-bottom: 10px;
        }
        .header p { font-size: 24px; color: #666; }
        .status {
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
            display: inline-block;
            margin-right: 10px;
            animation: pulse 2s infinite;
        }
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        .grid {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 25px;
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
        .voice-btn {
            width: 150px;
            height: 150px;
            border-radius: 50%;
            background: white;
            border: none;
            font-size: 60px;
            cursor: pointer;
            transition: all 0.3s;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin: 20px 0;
        }
        .voice-btn:hover { transform: scale(1.1); }
        .voice-btn.active {
            animation: listening 1s infinite;
            background: #FFE66D;
        }
        @keyframes listening {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        .voice-status {
            font-size: 24px;
            margin: 20px 0;
            font-weight: bold;
        }
        .voice-response {
            background: rgba(255,255,255,0.2);
            padding: 20px;
            border-radius: 15px;
            font-size: 20px;
            min-height: 80px;
        }
        .med-item {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            border-left: 5px solid #667eea;
            margin-bottom: 20px;
        }
        .med-item h3 { font-size: 24px; margin-bottom: 10px; }
        .med-time {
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
            background: #4CAF50;
            color: white;
            transition: all 0.3s;
        }
        .btn:hover {
            background: #45a049;
            transform: translateY(-2px);
        }
        .btn.taken {
            background: #81C784;
            cursor: default;
        }
        .adherence {
            font-size: 72px;
            font-weight: bold;
            color: #4CAF50;
            text-align: center;
            margin: 20px 0;
        }
        .progress {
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
        .actions {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 15px;
            margin-bottom: 25px;
        }
        .action {
            background: white;
            padding: 25px;
            border-radius: 15px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            border: 3px solid transparent;
        }
        .action:hover {
            transform: translateY(-5px);
            border-color: #667eea;
        }
        .action .icon { font-size: 48px; margin-bottom: 10px; }
        .action .label { font-size: 18px; font-weight: bold; }
        @media (max-width: 768px) {
            .grid { grid-template-columns: 1fr; }
            .actions { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 KURO</h1>
            <p>Medication Reminder & Tracking System</p>
        </div>
        
        <div class="status">
            <div><span class="status-dot"></span><span id="status">✅ System Online</span></div>
            <div>👤 Ramesh Kumar</div>
            <div>📅 Today: 3 medications</div>
        </div>
        
        <div class="actions">
            <div class="action" onclick="alert('📷 Prescription Scanner\\n\\nTake photo → AI extracts → Auto-add meds')">
                <div class="icon">📷</div>
                <div class="label">Scan Prescription</div>
            </div>
            <div class="action" onclick="alert('💊 View all medications, schedules, and history')">
                <div class="icon">💊</div>
                <div class="label">My Medications</div>
            </div>
            <div class="action" onclick="alert('⏰ Manage notification times and preferences')">
                <div class="icon">⏰</div>
                <div class="label">Reminders</div>
            </div>
            <div class="action" onclick="alert('👨‍👩‍👧‍👦 Add family members for emergency alerts')">
                <div class="icon">👨‍👩‍👧‍👦</div>
                <div class="label">Family Contacts</div>
            </div>
        </div>
        
        <div class="grid">
            <div>
                <div class="card voice-card">
                    <h2>🎤 Voice Assistant</h2>
                    <button class="voice-btn" id="voiceBtn" onclick="toggleVoice()">🎤</button>
                    <div class="voice-status" id="voiceStatus">Click microphone to speak</div>
                    <div class="voice-response" id="voiceResponse">
                        Try: "What are my medications?" or "When is my next dose?"
                    </div>
                </div>
                
                <div class="card" style="margin-top: 25px;">
                    <h2>💊 Today's Medications</h2>
                    <div class="med-item">
                        <h3>💊 Metformin 500mg</h3>
                        <div style="color: #666;">Take with meals • Twice daily</div>
                        <div class="med-time">⏰ Next dose: 8:00 PM</div>
                        <button class="btn" onclick="markTaken(this, 'Metformin')">✓ Mark as Taken</button>
                    </div>
                    <div class="med-item">
                        <h3>💊 Lisinopril 10mg</h3>
                        <div style="color: #666;">Take in morning • Once daily</div>
                        <div class="med-time">✅ Taken today at 9:05 AM</div>
                        <button class="btn taken">✓ Already Taken</button>
                    </div>
                    <div class="med-item">
                        <h3>💊 Vitamin D 1000 IU</h3>
                        <div style="color: #666;">Take with food • Once daily</div>
                        <div class="med-time">⏰ Next dose: Tomorrow 9:00 AM</div>
                        <button class="btn" onclick="markTaken(this, 'Vitamin D')">✓ Mark as Taken</button>
                    </div>
                </div>
            </div>
            
            <div>
                <div class="card" style="text-align: center;">
                    <h2>📊 Adherence</h2>
                    <div class="adherence" id="adherence">85.7%</div>
                    <div class="progress">
                        <div class="progress-fill" id="progressFill" style="width: 85.7%"></div>
                    </div>
                    <div style="font-size: 20px; color: #666;" id="adherenceLabel">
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
        
        async function checkBackend() {
            try {
                const res = await fetch('/health');
                const data = await res.json();
                document.getElementById('status').textContent = '✅ Backend: ' + data.app;
            } catch (e) {
                document.getElementById('status').textContent = '⚠️ Backend Offline';
            }
        }
        
        function toggleVoice() {
            const btn = document.getElementById('voiceBtn');
            const status = document.getElementById('voiceStatus');
            const response = document.getElementById('voiceResponse');
            
            if (!voiceActive) {
                voiceActive = true;
                btn.classList.add('active');
                btn.textContent = '🔴';
                status.textContent = '🎤 Listening...';
                response.textContent = 'Speak now...';
                
                setTimeout(() => {
                    status.textContent = '🤔 Processing...';
                    setTimeout(() => {
                        status.textContent = '💬 Response:';
                        response.textContent = "You have 3 medications today: Metformin 500mg at 8:00 PM, Lisinopril 10mg (already taken), and Vitamin D 1000 IU tomorrow morning.";
                        btn.classList.remove('active');
                        btn.textContent = '🎤';
                        voiceActive = false;
                    }, 1500);
                }, 3000);
            }
        }
        
        function markTaken(btn, name) {
            if (btn.classList.contains('taken')) return;
            btn.textContent = '✓ Taken!';
            btn.classList.add('taken');
            setTimeout(() => {
                document.getElementById('adherence').textContent = '87.5%';
                document.getElementById('progressFill').style.width = '87.5%';
                document.getElementById('adherenceLabel').textContent = '13 of 14 doses taken on time';
            }, 1000);
        }
        
        window.addEventListener('load', () => {
            checkBackend();
            setInterval(checkBackend, 10000);
        });
    </script>
</body>
</html>"""

def open_browser():
    time.sleep(2)
    webbrowser.open('http://localhost:8000/ui')

if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════╗
║   🏥 KURO MEDICATION REMINDER SYSTEM                      ║
╚═══════════════════════════════════════════════════════════╝

🚀 Starting KURO...
🌐 Web UI: http://localhost:8000/ui
📚 API Docs: http://localhost:8000/docs
❤️  Health: http://localhost:8000/health

Press Ctrl+C to stop
""")
    
    threading.Thread(target=open_browser, daemon=True).start()
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="warning")
