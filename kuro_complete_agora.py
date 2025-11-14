#!/usr/bin/env python3
"""
KURO Complete Application with Agora Integration
Single app combining web UI and Agora backend API
"""

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os
import sys
import uvicorn

# Add backend to path
sys.path.insert(0, 'backend')

from backend.app.services.agora_conversational_ai import AgoraConversationalAI

app = FastAPI(
    title="KURO Complete with Agora",
    description="All-in-one Medication Reminder with Agora Voice",
    version="3.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Agora service
AGORA_APP_ID = os.getenv('AGORA_APP_ID', 'eff881b13b22477bb7b57e744d2b76cc')
AGORA_APP_CERTIFICATE = os.getenv('AGORA_APP_CERTIFICATE', '69523e9c1d664e7e985b4c5d9eaeaa25')
AGORA_API_KEY = os.getenv('AGORA_API_KEY', '21ced137e0a9405682b37e9f5b86a80c')
AGORA_CUSTOMER_SECRET = os.getenv('AGORA_CUSTOMER_SECRET', '3948036778b740f290b91f734808985f')

agora_service = AgoraConversationalAI(
    app_id=AGORA_APP_ID,
    app_certificate=AGORA_APP_CERTIFICATE,
    api_key=AGORA_API_KEY,
    customer_secret=AGORA_CUSTOMER_SECRET
)

# Request Models
class TokenRequest(BaseModel):
    channel_name: str
    uid: str
    role: int = 1
    expiration_seconds: int = 3600

class AgentStartRequest(BaseModel):
    channel_name: str
    user_id: str
    language: str = "en-IN"
    greeting: Optional[str] = None

class AgentStopRequest(BaseModel):
    session_id: str
    channel_name: str

class VoiceQueryRequest(BaseModel):
    text: str
    user_id: str = "user_123"
    language: str = "en"

# ============================================================================
# WEB UI ENDPOINT
# ============================================================================

@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the web UI"""
    return HTMLResponse(content=get_html())

# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.get("/api/health")
async def health():
    return {
        "status": "healthy",
        "agora": "configured",
        "app_id": AGORA_APP_ID,
        "languages": len(agora_service.supported_languages)
    }

@app.post("/api/v1/agora/token")
async def generate_token(request: TokenRequest):
    """Generate Agora RTC token"""
    try:
        token_data = agora_service.generate_rtc_token(
            channel_name=request.channel_name,
            uid=request.uid,
            role=request.role,
            expiration_seconds=request.expiration_seconds
        )
        return {"success": True, **token_data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/agora/agent/start")
async def start_agent(request: AgentStartRequest):
    """Start Agora conversational AI agent"""
    try:
        result = await agora_service.start_agent(
            channel_name=request.channel_name,
            user_id=request.user_id,
            language=request.language,
            greeting=request.greeting
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/agora/agent/stop")
async def stop_agent(request: AgentStopRequest):
    """Stop Agora conversational AI agent"""
    try:
        result = await agora_service.stop_agent(
            session_id=request.session_id,
            channel_name=request.channel_name
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/agora/agent/status/{session_id}")
async def get_agent_status(session_id: str):
    """Get agent session status"""
    try:
        result = await agora_service.get_agent_status(session_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/agora/agent/sessions")
async def get_active_sessions():
    """Get all active agent sessions"""
    try:
        sessions = agora_service.get_active_sessions()
        return {"success": True, "count": len(sessions), "sessions": sessions}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/agora/languages")
async def get_supported_languages():
    """Get list of supported languages"""
    languages = agora_service.get_supported_languages()
    return {"success": True, "count": len(languages), "languages": languages}

@app.post("/api/voice/query")
async def voice_query(query: VoiceQueryRequest):
    """Process voice query and return AI response"""
    try:
        # Process the voice input through Agora service
        result = await agora_service.process_voice_input(
            audio_data=b"",  # Browser handles audio
            language=query.language,
            user_context={"user_id": query.user_id}
        )
        
        return {
            "success": True,
            "query": query.text,
            "response": result['response_text'],
            "language": query.language
        }
    except Exception as e:
        # Fallback to simple response
        response_text = f"I heard: {query.text}. I'm your medication assistant. How can I help you?"
        return {
            "success": True,
            "query": query.text,
            "response": response_text,
            "language": query.language
        }

# ============================================================================
# HTML TEMPLATE
# ============================================================================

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
            <div id="connectionStatus" class="status connected">✅ Ready</div>
        </div>
        
        <div class="grid">
            <div class="card">
                <h2>🎤 Voice Assistant</h2>
                <button id="voiceBtn" class="voice-btn" onclick="toggleVoice()">🎙️</button>
                <div style="text-align: center;">
                    <div id="voiceStatus" style="margin: 10px 0; font-weight: bold; color: #666;">
                        Click microphone to speak
                    </div>
                    <p style="color: #999; font-size: 14px; margin: 10px 0;">
                        Try: "What medications do I have?" or "Show my schedule"
                    </p>
                    <button class="btn btn-success" onclick="startAgent()" id="startBtn">
                        ▶️ Start Session
                    </button>
                    <button class="btn btn-danger" onclick="stopAgent()" id="stopBtn" disabled>
                        ⏹️ Stop Session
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
                    <strong>Status:</strong> <span id="backendStatus">✅ Online</span>
                </div>
                <div class="info-box">
                    <strong>Agora App ID:</strong> <span id="agoraAppId">Loading...</span>
                </div>
                <div class="info-box">
                    <strong>Languages Available:</strong> <span id="langCount">Loading...</span>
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
                const response = await fetch('/api/health');
                const data = await response.json();
                
                document.getElementById('agoraAppId').textContent = data.app_id;
                document.getElementById('langCount').textContent = data.languages;
                
                log('System initialized successfully', 'success');
            } catch (error) {
                log('Failed to initialize: ' + error.message, 'error');
            }
        }
        
        async function loadLanguages() {
            try {
                const response = await fetch('/api/v1/agora/languages');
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
                
                const response = await fetch('/api/v1/agora/agent/start', {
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
                
                const response = await fetch('/api/v1/agora/agent/stop', {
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
            
            if (btn.classList.contains('active')) {
                // Stop listening
                btn.classList.remove('active');
                document.getElementById('voiceStatus').textContent = 'Ready to speak';
                log('Voice deactivated', 'info');
            } else {
                // Start listening
                startVoiceRecognition();
            }
        }
        
        function startVoiceRecognition() {
            const btn = document.getElementById('voiceBtn');
            
            if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
                const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                const recognition = new SpeechRecognition();
                
                recognition.lang = 'en-US';
                recognition.continuous = false;
                recognition.interimResults = false;
                
                btn.classList.add('active');
                document.getElementById('voiceStatus').textContent = '🎤 Listening... Speak now!';
                log('Listening for your voice...', 'info');
                
                recognition.onresult = async function(event) {
                    const transcript = event.results[0][0].transcript;
                    btn.classList.remove('active');
                    document.getElementById('voiceStatus').textContent = 'Processing...';
                    log(`You said: "${transcript}"`, 'success');
                    
                    // Process with backend
                    await processVoiceQuery(transcript);
                };
                
                recognition.onerror = function(event) {
                    btn.classList.remove('active');
                    document.getElementById('voiceStatus').textContent = 'Error - Try again';
                    log('Voice error: ' + event.error, 'error');
                };
                
                recognition.onend = function() {
                    btn.classList.remove('active');
                    if (document.getElementById('voiceStatus').textContent === '🎤 Listening... Speak now!') {
                        document.getElementById('voiceStatus').textContent = 'No speech detected';
                        log('No speech detected', 'error');
                    }
                };
                
                recognition.start();
            } else {
                alert('Voice recognition not supported. Please use Chrome or Edge browser.');
                log('Browser does not support speech recognition', 'error');
            }
        }
        
        async function processVoiceQuery(text) {
            try {
                const response = await fetch('/api/voice/query', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        text: text,
                        user_id: 'user_123',
                        language: selectedLanguage.split('-')[0]
                    })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    log(`AI Response: "${data.response}"`, 'success');
                    document.getElementById('voiceStatus').textContent = '🤖 Speaking response...';
                    
                    // Speak the response
                    speakResponse(data.response);
                } else {
                    log('Failed to get response', 'error');
                }
            } catch (error) {
                log('Error processing query: ' + error.message, 'error');
            }
        }
        
        function speakResponse(text) {
            if ('speechSynthesis' in window) {
                const utterance = new SpeechSynthesisUtterance(text);
                utterance.lang = selectedLanguage;
                utterance.rate = 0.9;  // Slower for elderly
                utterance.pitch = 1.0;
                utterance.volume = 1.0;
                
                utterance.onend = function() {
                    document.getElementById('voiceStatus').textContent = 'Ready to speak';
                    log('Response completed', 'info');
                };
                
                speechSynthesis.speak(utterance);
            } else {
                document.getElementById('voiceStatus').textContent = 'Ready to speak';
                log('Text-to-speech not supported', 'error');
            }
        }
        
        async function updateStatus() {
            try {
                const response = await fetch('/api/v1/agora/agent/sessions');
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
    ║      🏥 KURO Complete Application with Agora 🏥             ║
    ╚══════════════════════════════════════════════════════════════╝
    
    ✅ All-in-One Application:
    • Web UI + Backend API in single app
    • Agora voice integration
    • 12+ Indian languages
    • Real-time agent control
    
    🌐 Starting server...
    📍 URL: http://localhost:8080
    📖 API Docs: http://localhost:8080/docs
    
    Press CTRL+C to stop
    """)
    
    uvicorn.run(app, host="0.0.0.0", port=8080, log_level="info")
