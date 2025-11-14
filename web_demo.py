#!/usr/bin/env python3
"""
SwasthAI Web UI Demo
A complete web-based demo showing the elderly-friendly UI/UX
"""

import json
import http.server
import socketserver
from urllib.parse import urlparse, parse_qs
import threading
import webbrowser
import time

class SwasthAIWebHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/' or path == '/index.html':
            self.serve_main_page()
        elif path == '/api/medications':
            self.serve_api_medications()
        elif path == '/api/voice':
            self.serve_api_voice()
        elif path.endswith('.css'):
            self.serve_css()
        elif path.endswith('.js'):
            self.serve_js()
        else:
            self.send_error(404)
    
    def do_POST(self):
        """Handle POST requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        if path == '/api/voice':
            self.handle_voice_query(post_data)
        elif path == '/api/medication/taken':
            self.handle_medication_taken(post_data)
        else:
            self.send_error(404)
    
    def serve_main_page(self):
        """Serve the main HTML page"""
        html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SwasthAI - Medication Reminder</title>
    <style>
        /* Elderly-friendly CSS */
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        
        body {
            font-family: 'Arial', sans-serif;
            font-size: 20px;
            line-height: 1.6;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            color: #333;
            min-height: 100vh;
        }
        
        .container {
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .header {
            background: #2E7D32;
            color: white;
            padding: 30px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 30px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        
        .header h1 {
            font-size: 36px;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 22px;
            opacity: 0.9;
        }
        
        .welcome-card {
            background: white;
            padding: 30px;
            border-radius: 15px;
            margin-bottom: 25px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            border-left: 5px solid #2E7D32;
        }
        
        .welcome-card h2 {
            font-size: 28px;
            color: #2E7D32;
            margin-bottom: 15px;
        }
        
        .quick-actions {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .action-btn {
            background: #1976D2;
            color: white;
            padding: 25px;
            border: none;
            border-radius: 15px;
            font-size: 20px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 15px;
            min-height: 80px;
        }
        
        .action-btn:hover {
            background: #1565C0;
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.15);
        }
        
        .action-btn.primary {
            background: #2E7D32;
        }
        
        .action-btn.primary:hover {
            background: #1B5E20;
        }
        
        .action-btn.voice {
            background: #FF6F00;
            font-size: 24px;
            min-height: 100px;
        }
        
        .action-btn.voice:hover {
            background: #E65100;
        }
        
        .medication-card {
            background: white;
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            border-left: 5px solid #FF6F00;
        }
        
        .medication-card h3 {
            font-size: 24px;
            color: #2E7D32;
            margin-bottom: 10px;
        }
        
        .medication-info {
            font-size: 18px;
            margin-bottom: 15px;
            color: #666;
        }
        
        .medication-time {
            font-size: 22px;
            font-weight: bold;
            color: #FF6F00;
            margin-bottom: 15px;
        }
        
        .taken-btn {
            background: #388E3C;
            color: white;
            padding: 15px 30px;
            border: none;
            border-radius: 10px;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .taken-btn:hover {
            background: #2E7D32;
        }
        
        .taken-btn.taken {
            background: #4CAF50;
            cursor: default;
        }
        
        .voice-interface {
            background: white;
            padding: 30px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 25px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            border: 3px solid #FF6F00;
        }
        
        .voice-status {
            font-size: 24px;
            margin-bottom: 20px;
            color: #FF6F00;
            font-weight: bold;
        }
        
        .voice-response {
            background: #f5f5f5;
            padding: 20px;
            border-radius: 10px;
            margin-top: 20px;
            font-size: 20px;
            color: #333;
            min-height: 60px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .icon {
            font-size: 28px;
        }
        
        .status-indicator {
            display: inline-block;
            width: 12px;
            height: 12px;
            border-radius: 50%;
            margin-right: 10px;
        }
        
        .status-online {
            background: #4CAF50;
        }
        
        .status-offline {
            background: #F44336;
        }
        
        .adherence-chart {
            background: white;
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 25px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        
        .adherence-percentage {
            font-size: 48px;
            font-weight: bold;
            color: #2E7D32;
            text-align: center;
            margin-bottom: 10px;
        }
        
        .adherence-label {
            text-align: center;
            font-size: 20px;
            color: #666;
        }
        
        @media (max-width: 600px) {
            .container {
                padding: 10px;
            }
            
            .header h1 {
                font-size: 28px;
            }
            
            .quick-actions {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 SwasthAI</h1>
            <p>Your Medication Reminder Assistant</p>
        </div>
        
        <div class="welcome-card">
            <h2>Welcome, Ramesh Kumar! 👋</h2>
            <p><span class="status-indicator status-online"></span>System is online and monitoring your medications</p>
        </div>
        
        <div class="quick-actions">
            <button class="action-btn primary" onclick="scanPrescription()">
                <span class="icon">📷</span>
                Scan New Prescription
            </button>
            <button class="action-btn" onclick="viewMedications()">
                <span class="icon">💊</span>
                View My Medications
            </button>
            <button class="action-btn voice" onclick="toggleVoice()">
                <span class="icon">🎤</span>
                <span id="voice-text">Ask About Medications</span>
            </button>
        </div>
        
        <div class="voice-interface" id="voice-interface" style="display: none;">
            <div class="voice-status" id="voice-status">Click the microphone to start</div>
            <div class="voice-response" id="voice-response">Voice responses will appear here...</div>
        </div>
        
        <div class="adherence-chart">
            <h3 style="text-align: center; margin-bottom: 20px; font-size: 24px;">This Week's Adherence</h3>
            <div class="adherence-percentage">85.7%</div>
            <div class="adherence-label">12 of 14 doses taken on time</div>
        </div>
        
        <div id="medications-container">
            <h2 style="margin-bottom: 20px; font-size: 28px; color: #2E7D32;">📋 Today's Medications</h2>
            
            <div class="medication-card">
                <h3>💊 Metformin 500mg</h3>
                <div class="medication-info">Take with meals • Twice daily</div>
                <div class="medication-time">⏰ Next dose: 8:00 PM</div>
                <button class="taken-btn" onclick="markTaken(this, 'Metformin')">✓ Mark as Taken</button>
            </div>
            
            <div class="medication-card">
                <h3>💊 Lisinopril 10mg</h3>
                <div class="medication-info">Take in the morning • Once daily</div>
                <div class="medication-time">✅ Taken today at 9:05 AM</div>
                <button class="taken-btn taken">✓ Already Taken</button>
            </div>
            
            <div class="medication-card">
                <h3>💊 Vitamin D 1000 IU</h3>
                <div class="medication-info">Take with food • Once daily</div>
                <div class="medication-time">⏰ Next dose: Tomorrow 9:00 AM</div>
                <button class="taken-btn" onclick="markTaken(this, 'Vitamin D')">✓ Mark as Taken</button>
            </div>
        </div>
    </div>

    <script>
        let voiceActive = false;
        
        function scanPrescription() {
            alert('📷 Prescription scanner would open here.\\n\\nIn the full app, you would:\\n• Take a photo of your prescription\\n• AI would extract medication details\\n• New medications would be added automatically');
        }
        
        function viewMedications() {
            alert('💊 Medication list would open here.\\n\\nYou would see:\\n• All your current medications\\n• Dosage schedules\\n• Medication history\\n• Edit or remove medications');
        }
        
        function toggleVoice() {
            const voiceInterface = document.getElementById('voice-interface');
            const voiceText = document.getElementById('voice-text');
            const voiceStatus = document.getElementById('voice-status');
            const voiceResponse = document.getElementById('voice-response');
            
            if (!voiceActive) {
                voiceInterface.style.display = 'block';
                voiceText.textContent = 'Listening...';
                voiceStatus.textContent = '🎤 Listening for your question...';
                voiceResponse.textContent = 'Say something like: "What medications do I take?" or "When is my next dose?"';
                voiceActive = true;
                
                // Simulate voice recognition after 3 seconds
                setTimeout(() => {
                    voiceStatus.textContent = '🤔 Processing your question...';
                    setTimeout(() => {
                        voiceStatus.textContent = '💬 Here\\'s your answer:';
                        voiceResponse.innerHTML = '🗣️ "You have 3 medications today. Your next dose is Metformin 500mg at 8:00 PM. Remember to take it with food. Would you like me to set a reminder?"';
                        voiceText.textContent = 'Ask Another Question';
                    }, 1500);
                }, 3000);
            } else {
                voiceInterface.style.display = 'none';
                voiceText.textContent = 'Ask About Medications';
                voiceActive = false;
            }
        }
        
        function markTaken(button, medicationName) {
            if (button.classList.contains('taken')) return;
            
            button.textContent = '✓ Taken!';
            button.classList.add('taken');
            
            // Show confirmation
            setTimeout(() => {
                alert(`✅ Great! ${medicationName} marked as taken.\\n\\nTime: ${new Date().toLocaleTimeString()}\\nAdherence updated: +1 dose`);
            }, 500);
            
            // Update adherence percentage
            setTimeout(() => {
                const percentage = document.querySelector('.adherence-percentage');
                percentage.textContent = '87.5%';
                const label = document.querySelector('.adherence-label');
                label.textContent = '13 of 14 doses taken on time';
            }, 1000);
        }
        
        // Simulate real-time updates
        setInterval(() => {
            const now = new Date();
            const timeElements = document.querySelectorAll('.medication-time');
            // Update times dynamically (simplified for demo)
        }, 60000);
        
        // Welcome animation
        window.addEventListener('load', () => {
            document.body.style.opacity = '0';
            document.body.style.transition = 'opacity 0.5s ease';
            setTimeout(() => {
                document.body.style.opacity = '1';
            }, 100);
        });
    </script>
</body>
</html>
        """
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())
    
    def serve_api_medications(self):
        """Serve medications API"""
        medications = [
            {
                "id": "med_1",
                "name": "Metformin",
                "dosage": "500mg",
                "time": "8:00 PM",
                "taken": False
            },
            {
                "id": "med_2", 
                "name": "Lisinopril",
                "dosage": "10mg",
                "time": "9:00 AM",
                "taken": True
            }
        ]
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(medications).encode())
    
    def handle_voice_query(self, post_data):
        """Handle voice query"""
        response = {
            "status": "success",
            "response": "You have 3 medications today. Your next dose is Metformin 500mg at 8:00 PM."
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())
    
    def handle_medication_taken(self, post_data):
        """Handle medication taken"""
        response = {"status": "success", "message": "Medication marked as taken"}
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)
    print("🌐 Opening SwasthAI Web Demo...")
    webbrowser.open('http://localhost:8080')

def main():
    PORT = 8080
    
    print("🏥 SwasthAI Web UI Demo")
    print("=" * 30)
    print(f"🚀 Starting web demo on port {PORT}...")
    
    try:
        with socketserver.TCPServer(("", PORT), SwasthAIWebHandler) as httpd:
            print(f"✅ Web demo running at: http://localhost:{PORT}")
            print("")
            print("🎨 Features you'll see:")
            print("   • Elderly-friendly large fonts and buttons")
            print("   • High contrast colors for better visibility") 
            print("   • Medication tracking with visual feedback")
            print("   • Voice interface simulation")
            print("   • Adherence percentage tracking")
            print("   • Responsive design for all screen sizes")
            print("")
            print("🖱️  Try clicking the buttons to see interactions!")
            print("Press Ctrl+C to stop the demo")
            
            # Open browser in background
            browser_thread = threading.Thread(target=open_browser)
            browser_thread.daemon = True
            browser_thread.start()
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 Demo stopped by user")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ Port {PORT} is already in use")
            print("💡 Try: lsof -ti:8080 | xargs kill -9")
        else:
            print(f"❌ Error starting demo: {e}")

if __name__ == "__main__":
    main()
