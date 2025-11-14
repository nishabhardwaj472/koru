#!/usr/bin/env python3
"""
SwasthAI Mobile UI Demo
Shows the mobile-responsive elderly-friendly interface
"""

import json
import http.server
import socketserver
from urllib.parse import urlparse
import threading
import webbrowser
import time

class MobileUIHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/' or path == '/index.html':
            self.serve_mobile_page()
        else:
            self.send_error(404)
    
    def serve_mobile_page(self):
        """Serve the mobile-optimized HTML page"""
        html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=yes, maximum-scale=3.0">
    <title>SwasthAI Mobile - Medication Reminder</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        
        body {
            font-family: 'Arial', sans-serif;
            font-size: 22px;
            line-height: 1.5;
            background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
            color: #333;
            min-height: 100vh;
            padding: 10px;
        }
        
        .mobile-container {
            max-width: 400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            min-height: calc(100vh - 20px);
        }
        
        .header {
            background: linear-gradient(135deg, #2E7D32, #4CAF50);
            color: white;
            padding: 25px 20px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 28px;
            margin-bottom: 5px;
        }
        
        .header .time {
            font-size: 18px;
            opacity: 0.9;
        }
        
        .content {
            padding: 20px;
        }
        
        .greeting {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 15px;
            margin-bottom: 20px;
            border-left: 5px solid #2E7D32;
        }
        
        .greeting h2 {
            font-size: 24px;
            color: #2E7D32;
            margin-bottom: 8px;
        }
        
        .next-medication {
            background: linear-gradient(135deg, #FF6F00, #FF8F00);
            color: white;
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 20px;
            text-align: center;
        }
        
        .next-medication h3 {
            font-size: 20px;
            margin-bottom: 10px;
            opacity: 0.9;
        }
        
        .medication-name {
            font-size: 26px;
            font-weight: bold;
            margin-bottom: 8px;
        }
        
        .medication-time {
            font-size: 22px;
            margin-bottom: 15px;
        }
        
        .take-now-btn {
            background: white;
            color: #FF6F00;
            border: none;
            padding: 15px 30px;
            border-radius: 25px;
            font-size: 20px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            width: 100%;
        }
        
        .take-now-btn:hover {
            background: #f5f5f5;
            transform: scale(1.02);
        }
        
        .quick-actions {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            margin-bottom: 25px;
        }
        
        .action-btn {
            background: #1976D2;
            color: white;
            border: none;
            padding: 20px 15px;
            border-radius: 15px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            text-align: center;
            min-height: 80px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }
        
        .action-btn:hover {
            background: #1565C0;
            transform: translateY(-2px);
        }
        
        .action-btn.voice {
            grid-column: 1 / -1;
            background: #FF6F00;
            font-size: 20px;
            min-height: 70px;
            flex-direction: row;
        }
        
        .action-btn.voice:hover {
            background: #E65100;
        }
        
        .icon {
            font-size: 24px;
        }
        
        .medications-list {
            margin-bottom: 25px;
        }
        
        .medications-list h3 {
            font-size: 22px;
            color: #2E7D32;
            margin-bottom: 15px;
        }
        
        .medication-item {
            background: white;
            border: 2px solid #e0e0e0;
            border-radius: 12px;
            padding: 18px;
            margin-bottom: 12px;
            transition: all 0.3s ease;
        }
        
        .medication-item:hover {
            border-color: #2E7D32;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        
        .medication-item.taken {
            background: #e8f5e8;
            border-color: #4CAF50;
        }
        
        .med-name {
            font-size: 20px;
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
        }
        
        .med-details {
            font-size: 16px;
            color: #666;
            margin-bottom: 10px;
        }
        
        .med-status {
            font-size: 18px;
            font-weight: bold;
        }
        
        .med-status.pending {
            color: #FF6F00;
        }
        
        .med-status.taken {
            color: #4CAF50;
        }
        
        .adherence-card {
            background: linear-gradient(135deg, #2E7D32, #4CAF50);
            color: white;
            padding: 25px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 20px;
        }
        
        .adherence-percentage {
            font-size: 42px;
            font-weight: bold;
            margin-bottom: 8px;
        }
        
        .adherence-text {
            font-size: 16px;
            opacity: 0.9;
        }
        
        .voice-interface {
            background: #fff3e0;
            border: 3px solid #FF6F00;
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 20px;
            text-align: center;
            display: none;
        }
        
        .voice-status {
            font-size: 20px;
            color: #FF6F00;
            font-weight: bold;
            margin-bottom: 15px;
        }
        
        .voice-response {
            background: white;
            padding: 15px;
            border-radius: 10px;
            font-size: 18px;
            color: #333;
            min-height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .bottom-nav {
            position: fixed;
            bottom: 0;
            left: 50%;
            transform: translateX(-50%);
            background: white;
            border-radius: 25px 25px 0 0;
            padding: 15px;
            box-shadow: 0 -5px 20px rgba(0,0,0,0.1);
            width: 100%;
            max-width: 400px;
            display: flex;
            justify-content: space-around;
        }
        
        .nav-btn {
            background: none;
            border: none;
            padding: 10px;
            border-radius: 50%;
            font-size: 24px;
            cursor: pointer;
            transition: all 0.3s ease;
            width: 60px;
            height: 60px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .nav-btn:hover {
            background: #f0f0f0;
        }
        
        .nav-btn.active {
            background: #2E7D32;
            color: white;
        }
        
        .emergency-btn {
            position: fixed;
            top: 20px;
            right: 20px;
            background: #F44336;
            color: white;
            border: none;
            border-radius: 50%;
            width: 60px;
            height: 60px;
            font-size: 24px;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(244, 67, 54, 0.3);
            z-index: 1000;
        }
        
        @media (max-width: 480px) {
            body {
                padding: 0;
            }
            
            .mobile-container {
                border-radius: 0;
                min-height: 100vh;
            }
            
            .content {
                padding-bottom: 100px;
            }
        }
    </style>
</head>
<body>
    <button class="emergency-btn" onclick="emergency()" title="Emergency Contact">🚨</button>
    
    <div class="mobile-container">
        <div class="header">
            <h1>🏥 SwasthAI</h1>
            <div class="time" id="current-time">Loading...</div>
        </div>
        
        <div class="content">
            <div class="greeting">
                <h2>Good Evening, Ramesh! 👋</h2>
                <p>Time for your evening medication</p>
            </div>
            
            <div class="next-medication">
                <h3>⏰ Next Medication</h3>
                <div class="medication-name">💊 Metformin 500mg</div>
                <div class="medication-time">Due: 8:00 PM (in 15 minutes)</div>
                <button class="take-now-btn" onclick="takeNow()">✓ Take Now</button>
            </div>
            
            <div class="quick-actions">
                <button class="action-btn" onclick="scanPrescription()">
                    <span class="icon">📷</span>
                    <span>Scan Rx</span>
                </button>
                <button class="action-btn" onclick="viewAll()">
                    <span class="icon">📋</span>
                    <span>View All</span>
                </button>
                <button class="action-btn voice" onclick="toggleVoice()">
                    <span class="icon">🎤</span>
                    <span id="voice-text">Ask Question</span>
                </button>
            </div>
            
            <div class="voice-interface" id="voice-interface">
                <div class="voice-status" id="voice-status">Listening...</div>
                <div class="voice-response" id="voice-response">Say "What medications do I take?"</div>
            </div>
            
            <div class="adherence-card">
                <div class="adherence-percentage">85.7%</div>
                <div class="adherence-text">Weekly Adherence • 12 of 14 doses</div>
            </div>
            
            <div class="medications-list">
                <h3>📅 Today's Schedule</h3>
                
                <div class="medication-item taken">
                    <div class="med-name">💊 Lisinopril 10mg</div>
                    <div class="med-details">Morning • 9:00 AM • With food</div>
                    <div class="med-status taken">✅ Taken at 9:05 AM</div>
                </div>
                
                <div class="medication-item">
                    <div class="med-name">💊 Metformin 500mg</div>
                    <div class="med-details">Evening • 8:00 PM • With dinner</div>
                    <div class="med-status pending">⏰ Due in 15 minutes</div>
                </div>
                
                <div class="medication-item taken">
                    <div class="med-name">💊 Vitamin D 1000 IU</div>
                    <div class="med-details">Morning • 9:00 AM • With breakfast</div>
                    <div class="med-status taken">✅ Taken at 9:10 AM</div>
                </div>
            </div>
        </div>
    </div>
    
    <div class="bottom-nav">
        <button class="nav-btn active" onclick="showHome()">🏠</button>
        <button class="nav-btn" onclick="showMedications()">💊</button>
        <button class="nav-btn" onclick="showReports()">📊</button>
        <button class="nav-btn" onclick="showSettings()">⚙️</button>
    </div>

    <script>
        let voiceActive = false;
        
        // Update time
        function updateTime() {
            const now = new Date();
            const timeString = now.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
            const dateString = now.toLocaleDateString([], {weekday: 'long', month: 'short', day: 'numeric'});
            document.getElementById('current-time').textContent = `${timeString} • ${dateString}`;
        }
        
        setInterval(updateTime, 1000);
        updateTime();
        
        function takeNow() {
            if (confirm('💊 Mark Metformin 500mg as taken now?')) {
                alert('✅ Great! Metformin marked as taken.\\n\\nTime: ' + new Date().toLocaleTimeString() + '\\nNext dose: Tomorrow 8:00 PM');
                
                // Update the UI
                const nextMed = document.querySelector('.next-medication');
                nextMed.innerHTML = `
                    <h3>✅ Medication Taken!</h3>
                    <div class="medication-name">All doses complete for today</div>
                    <div class="medication-time">Next: Tomorrow 9:00 AM - Lisinopril</div>
                `;
                nextMed.style.background = 'linear-gradient(135deg, #4CAF50, #66BB6A)';
            }
        }
        
        function scanPrescription() {
            alert('📷 Camera would open here to scan your prescription.\\n\\nFeatures:\\n• Auto-detect medication names\\n• Extract dosage information\\n• Set up reminder schedule\\n• Verify with doctor if needed');
        }
        
        function viewAll() {
            alert('📋 Full medication list would open here.\\n\\nYou would see:\\n• All current medications\\n• Complete schedules\\n• Medication history\\n• Edit or remove options');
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
                voiceResponse.textContent = 'Try: "When is my next dose?" or "What did I take today?"';
                voiceActive = true;
                
                setTimeout(() => {
                    voiceStatus.textContent = '🤔 Understanding your question...';
                    setTimeout(() => {
                        voiceStatus.textContent = '💬 Here\\'s your answer:';
                        voiceResponse.innerHTML = '🗣️ "Your next medication is Metformin 500mg at 8:00 PM. That\\'s in about 15 minutes. I\\'ll remind you when it\\'s time!"';
                    }, 1500);
                }, 2000);
            } else {
                voiceInterface.style.display = 'none';
                voiceText.textContent = 'Ask Question';
                voiceActive = false;
            }
        }
        
        function emergency() {
            if (confirm('🚨 Emergency Contact\\n\\nThis will notify your family members and emergency contacts.\\n\\nProceed?')) {
                alert('📞 Emergency contacts notified:\\n\\n• Son: Raj Kumar\\n• Daughter: Priya Sharma\\n• Doctor: Dr. Gupta\\n\\nHelp is on the way!');
            }
        }
        
        function showHome() {
            alert('🏠 You\\'re already on the home screen!');
        }
        
        function showMedications() {
            alert('💊 Medications screen would show:\\n\\n• All your medications\\n• Detailed schedules\\n• Add new medications\\n• Edit existing ones');
        }
        
        function showReports() {
            alert('📊 Reports screen would show:\\n\\n• Weekly/monthly adherence\\n• Medication history\\n• Charts and graphs\\n• Share with doctor');
        }
        
        function showSettings() {
            alert('⚙️ Settings screen would show:\\n\\n• Font size adjustment\\n• High contrast mode\\n• Language selection\\n• Notification preferences\\n• Family contacts');
        }
        
        // Add touch feedback
        document.addEventListener('touchstart', function(e) {
            if (e.target.tagName === 'BUTTON') {
                e.target.style.transform = 'scale(0.95)';
            }
        });
        
        document.addEventListener('touchend', function(e) {
            if (e.target.tagName === 'BUTTON') {
                setTimeout(() => {
                    e.target.style.transform = 'scale(1)';
                }, 100);
            }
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
    """Open browser after a short delay"""
    time.sleep(2)
    print("📱 Opening SwasthAI Mobile Demo...")
    webbrowser.open('http://localhost:8081')

def main():
    PORT = 8081
    
    print("📱 SwasthAI Mobile UI Demo")
    print("=" * 30)
    print(f"🚀 Starting mobile demo on port {PORT}...")
    
    try:
        with socketserver.TCPServer(("", PORT), MobileUIHandler) as httpd:
            print(f"✅ Mobile demo running at: http://localhost:{PORT}")
            print("")
            print("📱 Mobile Features:")
            print("   • Touch-optimized large buttons")
            print("   • Elderly-friendly font sizes")
            print("   • Voice interface simulation")
            print("   • Emergency contact button")
            print("   • Bottom navigation")
            print("   • Real-time medication reminders")
            print("")
            print("💡 Resize your browser to mobile size or use dev tools!")
            print("Press Ctrl+C to stop the demo")
            
            # Open browser in background
            browser_thread = threading.Thread(target=open_browser)
            browser_thread.daemon = True
            browser_thread.start()
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 Mobile demo stopped")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ Port {PORT} is already in use")
            print("💡 Try: lsof -ti:8081 | xargs kill -9")
        else:
            print(f"❌ Error starting demo: {e}")

if __name__ == "__main__":
    main()
