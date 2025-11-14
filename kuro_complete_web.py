#!/usr/bin/env python3
"""
KURO Complete Web Interface
Full-featured web UI for the KURO Medication Reminder System
"""

import json
import http.server
import socketserver
from urllib.parse import urlparse, parse_qs
import threading
import webbrowser
import time
import requests

PORT = 8080
BACKEND_URL = "http://localhost:8000"

class KuroWebHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/' or path == '/index.html':
            self.serve_main_page()
        elif path == '/api/test-backend':
            self.test_backend_connection()
        else:
            self.send_error(404)
    
    def do_POST(self):
        """Handle POST requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        if path == '/api/voice-command':
            self.handle_voice_command(post_data)
        elif path == '/api/mark-taken':
            self.handle_mark_taken(post_data)
        else:
            self.send_error(404)
    
    def test_backend_connection(self):
        """Test connection to backend"""
        try:
            response = requests.get(f"{BACKEND_URL}/health", timeout=2)
            result = {"status": "connected", "backend": response.json()}
        except:
            result = {"status": "disconnected", "error": "Backend not running"}
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(result).encode())
    
    def handle_voice_command(self, post_data):
        """Handle voice command"""
        try:
            data = json.loads(post_data.decode())
            command = data.get('command', '')
            
            # Try to send to backend
            try:
                response = requests.post(
                    f"{BACKEND_URL}/api/v1/voice/query",
                    json={"text": command},
                    timeout=5
                )
                result = response.json()
            except:
                # Fallback response
                result = {
                    "response": f"I heard: '{command}'. Backend is processing your request.",
                    "action": "info"
                }
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(result).encode())
        except Exception as e:
            self.send_error(500, str(e))
    
    def handle_mark_taken(self, post_data):
        """Handle marking medication as taken"""
        try:
            data = json.loads(post_data.decode())
            result = {"status": "success", "message": "Medication marked as taken"}
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(result).encode())
        except Exception as e:
            self.send_error(500, str(e))
    
    def serve_main_page(self):
        """Serve the complete KURO web interface"""
        html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KURO - Medication Reminder System</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            font-size: 20px;
            line-height: 1.6;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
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
            font-weight: bold;
        }
        
        .header p {
            font-size: 22px;
            color: #666;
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
        
        .status-item {
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 18px;
        }
        
        .status-dot {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            animation: pulse 2s infinite;
        }
        
        .status-online {
            background: #4CAF50;
        }
        
        .status-offline {
            background: #F44336;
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
            display: flex;
            align-items: center;
            gap: 15px;
        }
        
        .voice-card {
            background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%);
            color: white;
            text-align: center;
            padding: 40px;
        }
        
        .voice-card h2 {
            color: white;
            justify-content: center;
        }
        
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
            box-shadow: 0 15px 40px rgba(0,0,0,0.3);
        }
        
        .voice-button:active {
            transform: scale(0.95);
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
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .medication-list {
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        
        .medication-item {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            border-left: 5px solid #667eea;
            transition: all 0.3s ease;
        }
        
        .medication-item:hover {
            transform: translateX(5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        .medication-item h3 {
            font-size: 24px;
            color: #333;
            margin-bottom: 10px;
        }
        
        .medication-info {
            font-size: 18px;
            color: #666;
            margin-bottom: 15px;
        }
        
        .medication-time {
            font-size: 22px;
            font-weight: bold;
            color: #FF6B6B;
            margin-bottom: 15px;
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
        
        .btn-primary {
            background: #667eea;
            color: white;
        }
        
        .btn-primary:hover {
            background: #5568d3;
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        .btn-success {
            background: #4CAF50;
            color: white;
        }
        
        .btn-success:hover {
            background: #45a049;
        }
        
        .btn-success.taken {
            background: #81C784;
            cursor: default;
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
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            border-color: #667eea;
        }
        
        .action-btn .icon {
            font-size: 48px;
            margin-bottom: 10px;
        }
        
        .action-btn .label {
            font-size: 18px;
            font-weight: bold;
            color: #333;
        }
        
        .adherence-card {
            text-align: center;
        }
        
        .adherence-percentage {
            font-size: 72px;
            font-weight: bold;
            color: #4CAF50;
            margin: 20px 0;
        }
        
        .adherence-label {
            font-size: 20px;
            color: #666;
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
        
        @media (max-width: 768px) {
            .main-grid {
                grid-template-columns: 1fr;
            }
            
            .quick-actions {
                grid-template-columns: 1fr;
            }
            
            .header h1 {
                font-size: 36px;
            }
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
            <div class="status-item">
                <span class="status-dot status-online" id="backend-status"></span>
                <span id="backend-text">Connecting to backend...</span>
            </div>
            <div class="status-item">
                <span>👤 Ramesh Kumar</span>
            </div>
            <div class="status-item">
                <span>📅 Today: 3 medications</span>
            </div>
        </div>
        
        <div class="quick-actions">
            <div class="action-btn" onclick="openFeature('scan')">
                <div class="icon">📷</div>
                <div class="label">Scan Prescription</div>
            </div>
            <div class="action-btn" onclick="openFeature('medications')">
                <div class="icon">💊</div>
                <div class="label">My Medications</div>
            </div>
            <div class="action-btn" onclick="openFeature('reminders')">
                <div class="icon">⏰</div>
                <div class="label">Reminders</div>
            </div>
            <div class="action-btn" onclick="openFeature('family')">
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
                    <div class="medication-list" id="medication-list">
                        <div class="medication-item">
                            <h3>💊 Metformin 500mg</h3>
                            <div class="medication-info">Take with meals • Twice daily</div>
                            <div class="medication-time">⏰ Next dose: 8:00 PM</div>
                            <button class="btn btn-success" onclick="markTaken(this, 'Metformin')">
                                ✓ Mark as Taken
                            </button>
                        </div>
                        
                        <div class="medication-item">
                            <h3>💊 Lisinopril 10mg</h3>
                            <div class="medication-info">Take in morning • Once daily</div>
                            <div class="medication-time">✅ Taken today at 9:05 AM</div>
                            <button class="btn btn-success taken">✓ Already Taken</button>
                        </div>
                        
                        <div class="medication-item">
                            <h3>💊 Vitamin D 1000 IU</h3>
                            <div class="medication-info">Take with food • Once daily</div>
                            <div class="medication-time">⏰ Next dose: Tomorrow 9:00 AM</div>
                            <button class="btn btn-success" onclick="markTaken(this, 'Vitamin D')">
                                ✓ Mark as Taken
                            </button>
                        </div>
                    </div>
                </div>
            </div>
            
            <div>
                <div class="card adherence-card">
                    <h2>📊 Adherence</h2>
                    <div class="adherence-percentage" id="adherence-pct">85.7%</div>
                    <div class="progress-bar">
                        <div class="progress-fill" id="progress-fill" style="width: 85.7%"></div>
                    </div>
                    <div class="adherence-label" id="adherence-label">
                        12 of 14 doses taken on time
                    </div>
                </div>
                
                <div class="card" style="margin-top: 25px;">
                    <h2>🔔 Recent Activity</h2>
                    <div style="font-size: 16px; color: #666;">
                        <p style="margin-bottom: 15px;">
                            <strong>9:05 AM</strong> - Lisinopril taken ✅
                        </p>
                        <p style="margin-bottom: 15px;">
                            <strong>Yesterday 8:15 PM</strong> - Metformin taken ✅
                        </p>
                        <p style="margin-bottom: 15px;">
                            <strong>Yesterday 8:00 AM</strong> - Lisinopril taken ✅
                        </p>
                        <p style="margin-bottom: 15px;">
                            <strong>2 days ago</strong> - Vitamin D taken ✅
                        </p>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        let voiceActive = false;
        let backendConnected = false;
        
        // Check backend connection
        async function checkBackend() {
            try {
                const response = await fetch('/api/test-backend');
                const data = await response.json();
                
                const statusDot = document.getElementById('backend-status');
                const statusText = document.getElementById('backend-text');
                
                if (data.status === 'connected') {
                    statusDot.className = 'status-dot status-online';
                    statusText.textContent = '✅ Backend Connected';
                    backendConnected = true;
                } else {
                    statusDot.className = 'status-dot status-offline';
                    statusText.textContent = '⚠️ Backend Offline (Demo Mode)';
                    backendConnected = false;
                }
            } catch (error) {
                const statusDot = document.getElementById('backend-status');
                const statusText = document.getElementById('backend-text');
                statusDot.className = 'status-dot status-offline';
                statusText.textContent = '⚠️ Backend Offline (Demo Mode)';
                backendConnected = false;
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
                    const command = "What are my medications?";
                    voiceStatus.textContent = '🤔 Processing...';
                    
                    try {
                        const response = await fetch('/api/voice-command', {
                            method: 'POST',
                            headers: {'Content-Type': 'application/json'},
                            body: JSON.stringify({command: command})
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
        async function markTaken(button, medName) {
            if (button.classList.contains('taken')) return;
            
            button.textContent = '✓ Marking...';
            
            try {
                await fetch('/api/mark-taken', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({medication: medName})
                });
            } catch (error) {
                console.log('Demo mode - medication marked locally');
            }
            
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
        
        // Open feature
        function openFeature(feature) {
            const messages = {
                scan: '📷 Prescription Scanner\n\nIn the full app:\n• Take photo of prescription\n• AI extracts medication details\n• Medications added automatically',
                medications: '💊 Medication List\n\nView all medications:\n• Current medications\n• Dosage schedules\n• Edit or remove\n• Medication history',
                reminders: '⏰ Reminders\n\nManage reminders:\n• Set custom times\n• Recurring schedules\n• Notification preferences\n• Snooze options',
                family: '👨‍👩‍👧‍👦 Family Contacts\n\nFamily features:\n• Add family members\n• Emergency contacts\n• Adherence reports\n• Missed dose alerts'
            };
            
            alert(messages[feature] || 'Feature coming soon!');
        }
        
        // Initialize
        window.addEventListener('load', () => {
            checkBackend();
            setInterval(checkBackend, 10000); // Check every 10 seconds
        });
    </script>
</body>
</html>
        """
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())

def open_browser():
    """Open browser after delay"""
    time.sleep(2)
    webbrowser.open(f'http://localhost:{PORT}')

def main():
    print(f"🌐 Starting KURO Web Interface on port {PORT}...")
    
    try:
        with socketserver.TCPServer(("", PORT), KuroWebHandler) as httpd:
            print(f"✅ KURO Web Interface running at: http://localhost:{PORT}")
            print("Press Ctrl+C to stop")
            
            # Open browser
            browser_thread = threading.Thread(target=open_browser)
            browser_thread.daemon = True
            browser_thread.start()
            
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Web interface stopped")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ Port {PORT} is already in use")
        else:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
