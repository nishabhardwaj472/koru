#!/usr/bin/env python3
"""
KURO Web App with Agora Integration
Complete medication reminder app with voice-enabled Agora features
"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="KURO Web App with Agora")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return HTMLResponse(content=get_html())

def get_html():
    return """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KURO - Agora Voice Assistant</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1200px; margin: 0 auto; }
        .header {
            background: white;
            padding: 30px;
            border-radius: 20px;
            text-align: center;
            margin-bottom: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        .header h1 {
            font-size: 48px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
        }
        .status {
            display: inline-block;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: bold;
            margin-top: 10px;
        }
        .status.connected { background: #4CAF50; color: white; }
        .status.disconnected { background: #f44336; color: white; }
        .card {
            background: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        .card h2 { color: #667eea; margin-bottom: 15px; }
        .btn {
            padding: 12px 24px;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            margin: 5px;
            transition: all 0.3s;
        }
        .btn-primary { background: #667eea; color: white; }
        .btn-primary:hover { background: #5568d3; transform: translateY(-2px); }
        .btn-success { background: #4CAF50; color: white; }
        .btn-success:hover { background: #45a049; }
        .btn-danger { background: #f44336; color: white; }
        .btn-danger:hover { background: #da190b; }
        .btn:disabled { opacity: 0.5; cursor: not-allowed; }
        .voice-btn {
            width: 120px;
            height: 120px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea, #764ba2);
            border: none;
            font-size: 50px;
            cursor: pointer;
            margin: 20px auto;
            display: block;
            box-shadow: 0 8px 25px rgba(0,0,0,0.2);
            transition: all 0.3s;
        }
        .voice-btn:hover { transform: scale(1.1); }
        .voice-btn.active {
            animation: pulse 1.5s infinite;
            background: linear-gradient(135deg, #4CAF50, #45a049);
        }
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
        }
        .info-box {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 10px;
            margin: 10px 0;
            border-left: 4px solid #667eea;
        }
        .language-selector {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
            gap: 10px;
            margin: 15px 0;
        }
        .language-btn {
            padding: 10px;
            border: 2px solid #ddd;
            border-radius: 8px;
            background: white;
            cursor: pointer;
            transition: all 0.3s;
        }
        .language-btn:hover { border-color: #667eea; }
        .language-btn.selected {
            border-color: #667eea;
            background: #667eea;
            color: white;
        }
        .log {
            background: #1e1e1e;
            color: #00ff00;
            padding: 15px;
            border-radius: 10px;
            font-family: 'Courier New', monospace;
            font-size: 14px;
            max-height: 300px;
            overflow-y: auto;
            margin-top: 15px;
        }
        .log-entry {
            margin: 5px 0;
            padding: 5px;
            border-left: 3px solid #00ff00;
            padding-left: 10px;
        }
        .log-entry.error { border-left-color: #ff0000; color: #ff0000; }
        .log-entry.success { border-left-color: #00ff00; }
        .log-entry.info { border-left-color: #00bfff; color: #00bfff; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 KURO</h1>
            <p>Voice-Enabled Medication Assistant with Agora</p>
            <div id="connectionStatus" class="status disconnected">⚠️ Connecting...</div>
        </div>
        
        <div class="grid">
            <div class="card">
                <h2>🎤 Agora Voice Assistant</h2>
                <button id="voiceBtn" class="voice-btn" onclick="toggleVoice()">🎙️</button>
                <div style="text-align: center;">
                    <div id="voiceStatus" style="margin: 10px 0; font-weight: bold; color: #666;">
                        Ready to start
                    </div>
                    <button class="btn btn-success" onclick="startAgent()" id="startBtn">
                        ▶️ Start Agent
                    </button>
                    <button class="btn btn-danger" onclick="stopAgent()" id="stopBtn" disabled>
                        ⏹️ Stop Agent
                    </button>
                </div>
                <div class="info-box" id="agentInfo" style="display: none;">
                    <strong>Session ID:</strong> <span id="sessionId">-</span><br>
                    <strong>Channel:</strong> <span id="channelName">-</span><br>
                    <strong>Language:</strong> <span id="currentLang">-</span><br>
                    <strong>Status:</strong> <span id="agentStatus">-</span>
                </div>
            </div>
            
            <div class="card">
                <h2>🌍 Select Language</h2>
                <div class="language-selector" id="languageSelector"></div>
            </div>
        </div>
        
        <div class="card">
            <h2>📊 Agora Integration Status</h2>
            <div class="grid">
                <div class="info-box">
                    <strong>Backend:</strong> <span id="backendStatus">Checking...</span>
                </div>
                <div class="info-box">
                    <strong>Agora App ID:</strong> <span id="agoraAppId">-</span>
                </div>
                <div class="info-box">
                    <strong>Languages Available:</strong> <span id="langCount">-</span>
                </div>
                <div class="info-box">
                    <strong>Active Sessions:</strong> <span id="activeSessions">0</span>
                </div>
            </div>
        </div>
        
        <div class="card">
            <h2>📝 Activity Log</h2>
            <div class="log" id="activityLog"></div>
        </div>
    </div>
    
    <script>
        const BACKEND_URL = 'http://localhost:8000';
        let currentSession = null;
        let selectedLanguage = 'hi-IN';
        let languages = [];
        
        // Initialize
        document.addEventListener('DOMContentLoaded', async function() {
            await checkBackend();
            await loadLanguages();
            setInterval(updateStatus, 5000);
        });
        
        async function checkBackend() {
            try {
                const response = await fetch(`${BACKEND_URL}/`);
                const data = await response.json();
                
                document.getElementById('connectionStatus').className = 'status connected';
                document.getElementById('connectionStatus').textContent = '✅ Connected';
                document.getElementById('backendStatus').textContent = '✅ Online';
                document.getElementById('agoraAppId').textContent = data.agora_config.app_id;
                document.getElementById('langCount').textContent = data.agora_config.languages_supported;
                
                log('Backend connected successfully', 'success');
            } catch (error) {
                document.getElementById('connectionStatus').className = 'status disconnected';
                document.getElementById('connectionStatus').textContent = '❌ Disconnected';
                document.getElementById('backendStatus').textContent = '❌ Offline';
                log('Failed to connect to backend: ' + error.message, 'error');
            }
        }
        
        async function loadLanguages() {
            try {
                const response = await fetch(`${BACKEND_URL}/api/v1/agora/languages`);
                const data = await response.json();
                languages = data.languages;
                
                const selector = document.getElementById('languageSelector');
                selector.innerHTML = '';
                
                languages.forEach(lang => {
                    const btn = document.createElement('button');
                    btn.className = 'language-btn';
                    if (lang.locale === selectedLanguage) btn.classList.add('selected');
                    btn.textContent = lang.name;
                    btn.onclick = () => selectLanguage(lang.locale, btn);
                    selector.appendChild(btn);
                });
                
                log(`Loaded ${languages.length} languages`, 'info');
            } catch (error) {
                log('Failed to load languages: ' + error.message, 'error');
            }
        }
        
        function selectLanguage(locale, btn) {
            selectedLanguage = locale;
            document.querySelectorAll('.language-btn').forEach(b => b.classList.remove('selected'));
            btn.classList.add('selected');
            log(`Language selected: ${locale}`, 'info');
        }
        
        async function startAgent() {
            try {
                const channelName = `kuro_${Date.now()}`;
                const userId = `user_${Math.random().toString(36).substr(2, 9)}`;
                
                log(`Starting agent in ${selectedLanguage}...`, 'info');
                
                const response = await fetch(`${BACKEND_URL}/api/v1/agora/agent/start`, {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        channel_name: channelName,
                        user_id: userId,
                        language: selectedLanguage
                    })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    currentSession = data;
                    document.getElementById('sessionId').textContent = data.session_id;
                    document.getElementById('channelName').textContent = data.channel_name;
                    document.getElementById('currentLang').textContent = data.language;
                    document.getElementById('agentStatus').textContent = data.status;
                    document.getElementById('agentInfo').style.display = 'block';
                    document.getElementById('voiceStatus').textContent = '🎤 Agent Active - Ready to talk!';
                    document.getElementById('startBtn').disabled = true;
                    document.getElementById('stopBtn').disabled = false;
                    
                    log(`Agent started: ${data.session_id}`, 'success');
                    log(`Greeting: ${data.greeting}`, 'info');
                } else {
                    log('Failed to start agent', 'error');
                }
            } catch (error) {
                log('Error starting agent: ' + error.message, 'error');
            }
        }
        
        async function stopAgent() {
            if (!currentSession) return;
            
            try {
                log('Stopping agent...', 'info');
                
                const response = await fetch(`${BACKEND_URL}/api/v1/agora/agent/stop`, {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        session_id: currentSession.session_id,
                        channel_name: currentSession.channel_name
                    })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    log(`Agent stopped. Duration: ${data.duration_seconds}s`, 'success');
                    currentSession = null;
                    document.getElementById('agentInfo').style.display = 'none';
                    document.getElementById('voiceStatus').textContent = 'Ready to start';
                    document.getElementById('startBtn').disabled = false;
                    document.getElementById('stopBtn').disabled = true;
                }
            } catch (error) {
                log('Error stopping agent: ' + error.message, 'error');
            }
        }
        
        function toggleVoice() {
            const btn = document.getElementById('voiceBtn');
            if (!currentSession) {
                alert('Please start an agent first!');
                return;
            }
            
            btn.classList.toggle('active');
            if (btn.classList.contains('active')) {
                document.getElementById('voiceStatus').textContent = '🎤 Listening...';
                log('Voice activated', 'info');
                // In production, this would connect to Agora RTC
            } else {
                document.getElementById('voiceStatus').textContent = '🎤 Agent Active - Ready to talk!';
                log('Voice deactivated', 'info');
            }
        }
        
        async function updateStatus() {
            try {
                const response = await fetch(`${BACKEND_URL}/api/v1/agora/agent/sessions`);
                const data = await response.json();
                document.getElementById('activeSessions').textContent = data.count;
            } catch (error) {
                // Silent fail
            }
        }
        
        function log(message, type = 'info') {
            const logDiv = document.getElementById('activityLog');
            const entry = document.createElement('div');
            entry.className = `log-entry ${type}`;
            const timestamp = new Date().toLocaleTimeString();
            entry.textContent = `[${timestamp}] ${message}`;
            logDiv.insertBefore(entry, logDiv.firstChild);
            
            // Keep only last 50 entries
            while (logDiv.children.length > 50) {
                logDiv.removeChild(logDiv.lastChild);
            }
        }
    </script>
</body>
</html>
"""

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║         🏥 KURO Web App with Agora Integration 🏥           ║
    ╚══════════════════════════════════════════════════════════════╝
    
    ✅ Features:
    • Voice-enabled Agora integration
    • 12+ Indian languages
    • Real-time agent control
    • Activity logging
    
    🌐 Starting web app...
    📍 URL: http://localhost:8080
    
    ⚠️  Make sure Agora backend is running on port 8000!
    
    Press CTRL+C to stop
    """)
    
    uvicorn.run(app, host="0.0.0.0", port=8080, log_level="info")
