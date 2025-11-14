#!/usr/bin/env python3
"""
KURO ALL-IN-ONE APPLICATION
Complete medication reminder system with voice conversation
Frontend + Backend + Conversational AI - All in ONE file!

Just run: python3 kuro_all_in_one.py
Then open: http://localhost:8000
"""

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import webbrowser
import threading
import time
from datetime import datetime
from typing import Optional, List
import json

# ============================================================================
# BACKEND - DATA MODELS
# ============================================================================

class VoiceQuery(BaseModel):
    text: str
    user_id: Optional[str] = "user_123"

class MedicationTaken(BaseModel):
    medication_id: str
    user_id: str
    timestamp: Optional[str] = None

# ============================================================================
# BACKEND - DATABASE (In-Memory)
# ============================================================================

medications_db = {
    "user_123": [
        {
            "id": "med_1",
            "name": "Metformin",
            "dosage": "500mg",
            "frequency": "Twice daily",
            "instructions": "Take with meals",
            "next_dose": "8:00 PM",
            "taken_today": False
        },
        {
            "id": "med_2",
            "name": "Lisinopril",
            "dosage": "10mg",
            "frequency": "Once daily",
            "instructions": "Take in morning",
            "next_dose": "9:00 AM",
            "taken_today": True
        },
        {
            "id": "med_3",
            "name": "Vitamin D",
            "dosage": "1000 IU",
            "frequency": "Once daily",
            "instructions": "Take with food",
            "next_dose": "Tomorrow 9:00 AM",
            "taken_today": False
        }
    ]
}

adherence_db = {
    "user_123": {
        "total_doses": 14,
        "taken_doses": 12,
        "percentage": 85.7
    }
}

# ============================================================================
# BACKEND - CONVERSATIONAL AI ENGINE
# ============================================================================

def process_voice_command(text: str, user_id: str) -> str:
    """Advanced conversational AI for medication management"""
    text_lower = text.lower()
    meds = medications_db.get(user_id, [])
    
    # Medication list queries
    if any(word in text_lower for word in ["what", "which", "list", "show", "tell"]) and \
       any(word in text_lower for word in ["medication", "medicine", "med", "pill", "drug", "take"]):
        if not meds:
            return "You don't have any medications registered yet. Would you like to add some?"
        
        response = f"You have {len(meds)} medications. "
        for med in meds:
            status = "already taken today" if med["taken_today"] else f"next dose at {med['next_dose']}"
            response += f"{med['name']} {med['dosage']}, {status}. "
        return response
    
    # Next dose queries
    elif any(word in text_lower for word in ["next", "when", "time"]) and \
         any(word in text_lower for word in ["dose", "medication", "medicine", "pill"]):
        upcoming = [m for m in meds if not m["taken_today"]]
        if not upcoming:
            return "Great news! You've taken all your medications for today. Keep up the excellent work!"
        
        next_med = upcoming[0]
        return f"Your next medication is {next_med['name']} {next_med['dosage']} at {next_med['next_dose']}. Remember to {next_med['instructions']}."
    
    # Adherence queries
    elif any(word in text_lower for word in ["adherence", "compliance", "doing", "progress", "track"]):
        adherence = adherence_db.get(user_id, {})
        pct = adherence.get("percentage", 0)
        taken = adherence.get("taken_doses", 0)
        total = adherence.get("total_doses", 0)
        
        if pct >= 90:
            feedback = "Excellent work! You're doing amazing!"
        elif pct >= 80:
            feedback = "You're doing great! Keep it up!"
        elif pct >= 70:
            feedback = "Good job! Let's try to improve a bit more."
        else:
            feedback = "Let's work together to improve your adherence."
        
        return f"Your medication adherence is {pct} percent. You've taken {taken} out of {total} doses on time. {feedback}"
    
    # Specific medication queries
    elif any(med["name"].lower() in text_lower for med in meds):
        for med in meds:
            if med["name"].lower() in text_lower:
                status = "You've already taken this today" if med["taken_today"] else f"Your next dose is at {med['next_dose']}"
                return f"{med['name']} {med['dosage']}. {med['instructions']}. Take it {med['frequency']}. {status}."
    
    # Help queries
    elif any(word in text_lower for word in ["help", "what can you", "commands", "how to use"]):
        return "I can help you with checking your medications, telling you when your next dose is, tracking your adherence, and answering questions about specific medications. Just ask me naturally, like talking to a friend!"
    
    # Greetings
    elif any(word in text_lower for word in ["hello", "hi", "hey", "good morning", "good evening", "good afternoon"]):
        hour = datetime.now().hour
        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        return f"{greeting}! I'm KURO, your medication reminder assistant. How can I help you stay healthy today?"
    
    # Thank you
    elif any(word in text_lower for word in ["thank", "thanks", "appreciate"]):
        return "You're very welcome! I'm always here to help you stay on track with your medications. Your health is important!"
    
    # Goodbye
    elif any(word in text_lower for word in ["bye", "goodbye", "see you", "talk later"]):
        return "Goodbye! Remember to take your medications on time. I'll be here whenever you need me. Stay healthy!"
    
    # Default response with suggestions
    else:
        return "I'm not sure I understood that. You can ask me things like: 'What are my medications?', 'When is my next dose?', or 'How is my adherence?'. What would you like to know?"

# ============================================================================
# BACKEND - FASTAPI APPLICATION
# ============================================================================

app = FastAPI(
    title="KURO All-in-One Medication Reminder",
    description="Complete medication reminder with voice conversation",
    version="3.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint - serves the complete UI"""
    return HTMLResponse(content=get_complete_html())

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "app": "KURO All-in-One",
        "version": "3.0.0",
        "timestamp": datetime.now().isoformat(),
        "features": ["voice", "medications", "adherence", "conversational-ai"]
    }

@app.post("/api/voice/query")
async def voice_query(query: VoiceQuery):
    """Process voice query with conversational AI"""
    try:
        response_text = process_voice_command(query.text, query.user_id)
        return {
            "success": True,
            "query": query.text,
            "response": response_text,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "response": "Sorry, I encountered an error. Please try again."
        }

@app.get("/api/medications/{user_id}")
async def get_medications(user_id: str):
    """Get user medications"""
    meds = medications_db.get(user_id, [])
    return {
        "success": True,
        "user_id": user_id,
        "medications": meds,
        "count": len(meds)
    }

@app.post("/api/medications/taken")
async def mark_medication_taken(data: MedicationTaken):
    """Mark medication as taken"""
    user_meds = medications_db.get(data.user_id, [])
    
    for med in user_meds:
        if med["id"] == data.medication_id:
            med["taken_today"] = True
            
            adherence = adherence_db.get(data.user_id, {})
            adherence["taken_doses"] = adherence.get("taken_doses", 0) + 1
            adherence["percentage"] = round((adherence["taken_doses"] / adherence["total_doses"]) * 100, 1)
            adherence_db[data.user_id] = adherence
            
            return {
                "success": True,
                "message": f"{med['name']} marked as taken",
                "adherence": adherence
            }
    
    return {"success": False, "message": "Medication not found"}

@app.get("/api/adherence/{user_id}")
async def get_adherence(user_id: str):
    """Get user adherence data"""
    adherence = adherence_db.get(user_id, {})
    return {
        "success": True,
        "user_id": user_id,
        "adherence": adherence
    }

# ============================================================================
# FRONTEND - COMPLETE HTML/CSS/JS (Embedded)
# ============================================================================

def get_complete_html():
    """Returns the complete HTML with embedded CSS and JavaScript"""
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KURO - All-in-One Medication Reminder</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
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
            animation: slideDown 0.5s ease;
        }
        
        @keyframes slideDown {
            from { transform: translateY(-50px); opacity: 0; }
            to { transform: translateY(0); opacity: 1; }
        }
        
        .header h1 {
            font-size: 56px;
            color: #667eea;
            margin-bottom: 10px;
            font-weight: bold;
        }
        
        .header p { font-size: 24px; color: #666; }
        
        .badge {
            display: inline-block;
            background: #4CAF50;
            color: white;
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: bold;
            margin-top: 10px;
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
            flex-wrap: wrap;
            gap: 15px;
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
            background: #4CAF50;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.6; transform: scale(1.1); }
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
            gap: 10px;
        }
        
        .voice-card {
            background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%);
            color: white;
            text-align: center;
            padding: 40px;
        }
        
        .voice-card h2 { color: white; justify-content: center; }
        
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
        
        .voice-button.listening {
            animation: listening 1s infinite;
            background: #FFE66D;
        }
        
        @keyframes listening {
            0%, 100% { transform: scale(1); box-shadow: 0 10px 30px rgba(0,0,0,0.2); }
            50% { transform: scale(1.1); box-shadow: 0 15px 50px rgba(255,230,109,0.5); }
        }
        
        .voice-button.speaking {
            animation: speaking 0.5s infinite;
            background: #4CAF50;
        }
        
        @keyframes speaking {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        
        .voice-status {
            font-size: 24px;
            margin: 20px 0;
            font-weight: bold;
            min-height: 30px;
        }
        
        .voice-transcript {
            background: rgba(255,255,255,0.2);
            padding: 20px;
            border-radius: 15px;
            margin: 15px 0;
            font-size: 18px;
            min-height: 60px;
            font-style: italic;
        }
        
        .voice-response {
            background: rgba(255,255,255,0.3);
            padding: 20px;
            border-radius: 15px;
            font-size: 20px;
            min-height: 80px;
            line-height: 1.6;
        }
        
        .med-item {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            border-left: 5px solid #667eea;
            margin-bottom: 20px;
            transition: all 0.3s ease;
        }
        
        .med-item:hover {
            transform: translateX(5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        .med-item.taken {
            border-left-color: #4CAF50;
            opacity: 0.8;
        }
        
        .med-item h3 {
            font-size: 24px;
            color: #333;
            margin-bottom: 10px;
        }
        
        .med-info {
            font-size: 16px;
            color: #666;
            margin-bottom: 10px;
        }
        
        .med-time {
            font-size: 22px;
            font-weight: bold;
            color: #FF6B6B;
            margin: 15px 0;
        }
        
        .med-time.taken {
            color: #4CAF50;
        }
        
        .btn {
            padding: 15px 30px;
            border: none;
            border-radius: 10px;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            background: #4CAF50;
            color: white;
        }
        
        .btn:hover {
            background: #45a049;
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(76, 175, 80, 0.4);
        }
        
        .btn.taken {
            background: #81C784;
            cursor: default;
        }
        
        .adherence-percentage {
            font-size: 72px;
            font-weight: bold;
            color: #4CAF50;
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
        
        .notification {
            position: fixed;
            top: 20px;
            right: 20px;
            background: white;
            padding: 20px 30px;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
            z-index: 1000;
            animation: slideIn 0.3s ease;
        }
        
        @keyframes slideIn {
            from { transform: translateX(400px); opacity: 0; }
            to { transform: translateX(0); opacity: 1; }
        }
        
        @media (max-width: 768px) {
            .main-grid { grid-template-columns: 1fr; }
            .header h1 { font-size: 40px; }
            .voice-button { width: 120px; height: 120px; font-size: 50px; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 KURO</h1>
            <p>All-in-One Medication Reminder with Voice AI</p>
            <span class="badge">✨ Frontend + Backend + AI Integrated</span>
        </div>
        
        <div class="status-bar">
            <div class="status-item">
                <span class="status-dot"></span>
                <span id="backend-status">Connecting...</span>
            </div>
            <div class="status-item">
                👤 <span id="user-name">Ramesh Kumar</span>
            </div>
            <div class="status-item">
                📅 Today: <span id="med-count">3</span> medications
            </div>
        </div>
        
        <div class="main-grid">
            <div>
                <div class="card voice-card">
                    <h2>🎤 Voice Assistant</h2>
                    <button class="voice-button" id="voiceBtn" onclick="toggleVoice()">🎤</button>
                    <div class="voice-status" id="voiceStatus">Click microphone to speak</div>
                    <div class="voice-transcript" id="voiceTranscript">Your words will appear here...</div>
                    <div class="voice-response" id="voiceResponse">
                        KURO's response will appear here. Try: "What are my medications?" or "When is my next dose?"
                    </div>
                </div>
                
                <div class="card" style="margin-top: 25px;">
                    <h2>💊 Today's Medications</h2>
                    <div id="medicationList">
                        <!-- Medications loaded here -->
                    </div>
                </div>
            </div>
            
            <div>
                <div class="card" style="text-align: center;">
                    <h2>📊 Adherence</h2>
                    <div class="adherence-percentage" id="adherencePercentage">85.7%</div>
                    <div class="progress-bar">
                        <div class="progress-fill" id="progressFill" style="width: 85.7%"></div>
                    </div>
                    <div style="font-size: 20px; color: #666;" id="adherenceLabel">
                        12 of 14 doses taken on time
                    </div>
                </div>
                
                <div class="card" style="margin-top: 25px;">
                    <h2>🔔 Recent Activity</h2>
                    <div style="font-size: 16px; color: #666;">
                        <p style="margin-bottom: 15px; padding-bottom: 15px; border-bottom: 1px solid #eee;">
                            <strong>9:05 AM</strong> - Lisinopril taken ✅
                        </p>
                        <p style="margin-bottom: 15px; padding-bottom: 15px; border-bottom: 1px solid #eee;">
                            <strong>Yesterday 8:15 PM</strong> - Metformin taken ✅
                        </p>
                        <p style="margin-bottom: 15px; padding-bottom: 15px; border-bottom: 1px solid #eee;">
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
        // Configuration
        const API_BASE = window.location.origin;
        const USER_ID = 'user_123';
        
        // Voice recognition
        let recognition = null;
        let synthesis = window.speechSynthesis;
        let isListening = false;
        let isSpeaking = false;
        
        // Initialize speech recognition
        function initSpeechRecognition() {
            if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
                const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                recognition = new SpeechRecognition();
                recognition.continuous = false;
                recognition.interimResults = true;
                recognition.lang = 'en-US';
                
                recognition.onstart = () => {
                    isListening = true;
                    updateVoiceUI('listening');
                };
                
                recognition.onresult = (event) => {
                    let transcript = '';
                    for (let i = event.resultIndex; i < event.results.length; i++) {
                        transcript += event.results[i][0].transcript;
                    }
                    document.getElementById('voiceTranscript').textContent = transcript;
                    
                    if (event.results[event.results.length - 1].isFinal) {
                        processVoiceCommand(transcript);
                    }
                };
                
                recognition.onerror = (event) => {
                    console.error('Speech recognition error:', event.error);
                    isListening = false;
                    updateVoiceUI('error');
                    document.getElementById('voiceStatus').textContent = '❌ Error: ' + event.error;
                };
                
                recognition.onend = () => {
                    isListening = false;
                    if (!isSpeaking) {
                        updateVoiceUI('idle');
                    }
                };
                
                return true;
            } else {
                document.getElementById('voiceStatus').textContent = '⚠️ Voice not supported in this browser';
                return false;
            }
        }
        
        // Toggle voice
        function toggleVoice() {
            if (!recognition) {
                if (!initSpeechRecognition()) {
                    alert('Voice recognition not supported. Please use Chrome, Edge, or Safari.');
                    return;
                }
            }
            
            if (isListening) {
                recognition.stop();
            } else {
                document.getElementById('voiceTranscript').textContent = 'Listening...';
                document.getElementById('voiceResponse').textContent = 'Speak now...';
                recognition.start();
            }
        }
        
        // Update voice UI
        function updateVoiceUI(state) {
            const btn = document.getElementById('voiceBtn');
            const status = document.getElementById('voiceStatus');
            
            btn.className = 'voice-button';
            
            switch(state) {
                case 'listening':
                    btn.classList.add('listening');
                    btn.textContent = '🔴';
                    status.textContent = '🎤 Listening... Speak now';
                    break;
                case 'processing':
                    btn.textContent = '🤔';
                    status.textContent = '🤔 Processing...';
                    break;
                case 'speaking':
                    btn.classList.add('speaking');
                    btn.textContent = '🔊';
                    status.textContent = '🔊 KURO is speaking...';
                    break;
                case 'error':
                    btn.textContent = '❌';
                    setTimeout(() => updateVoiceUI('idle'), 2000);
                    break;
                default:
                    btn.textContent = '🎤';
                    status.textContent = 'Click microphone to speak';
            }
        }
        
        // Process voice command
        async function processVoiceCommand(text) {
            updateVoiceUI('processing');
            
            try {
                const response = await fetch(`${API_BASE}/api/voice/query`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text: text, user_id: USER_ID })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    document.getElementById('voiceResponse').textContent = data.response;
                    speakResponse(data.response);
                } else {
                    document.getElementById('voiceResponse').textContent = 'Sorry, I encountered an error.';
                    updateVoiceUI('idle');
                }
            } catch (error) {
                console.error('Error:', error);
                document.getElementById('voiceResponse').textContent = 'Sorry, could not process request.';
                updateVoiceUI('idle');
            }
        }
        
        // Speak response
        function speakResponse(text) {
            if (!synthesis) {
                updateVoiceUI('idle');
                return;
            }
            
            synthesis.cancel();
            
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.rate = 0.9;
            utterance.pitch = 1.0;
            utterance.volume = 1.0;
            
            utterance.onstart = () => {
                isSpeaking = true;
                updateVoiceUI('speaking');
            };
            
            utterance.onend = () => {
                isSpeaking = false;
                updateVoiceUI('idle');
            };
            
            utterance.onerror = (event) => {
                console.error('Speech error:', event);
                isSpeaking = false;
                updateVoiceUI('idle');
            };
            
            synthesis.speak(utterance);
        }
        
        // Load medications
        async function loadMedications() {
            try {
                const response = await fetch(`${API_BASE}/api/medications/${USER_ID}`);
                const data = await response.json();
                
                if (data.success) {
                    displayMedications(data.medications);
                    document.getElementById('med-count').textContent = data.count;
                }
            } catch (error) {
                console.error('Error loading medications:', error);
            }
        }
        
        // Display medications
        function displayMedications(medications) {
            const list = document.getElementById('medicationList');
            list.innerHTML = '';
            
            medications.forEach(med => {
                const item = document.createElement('div');
                item.className = 'med-item' + (med.taken_today ? ' taken' : '');
                
                const timeClass = med.taken_today ? 'med-time taken' : 'med-time';
                const timeText = med.taken_today ? `✅ Taken today` : `⏰ Next dose: ${med.next_dose}`;
                
                item.innerHTML = `
                    <h3>💊 ${med.name} ${med.dosage}</h3>
                    <div class="med-info">${med.instructions} • ${med.frequency}</div>
                    <div class="${timeClass}">${timeText}</div>
                    <button class="btn ${med.taken_today ? 'taken' : ''}" 
                            onclick="markTaken('${med.id}')" 
                            ${med.taken_today ? 'disabled' : ''}>
                        ${med.taken_today ? '✓ Already Taken' : '✓ Mark as Taken'}
                    </button>
                `;
                
                list.appendChild(item);
            });
        }
        
        // Mark medication as taken
        async function markTaken(medId) {
            try {
                const response = await fetch(`${API_BASE}/api/medications/taken`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        medication_id: medId,
                        user_id: USER_ID,
                        timestamp: new Date().toISOString()
                    })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    showNotification(`✅ ${data.message}`);
                    loadMedications();
                    updateAdherence(data.adherence);
                }
            } catch (error) {
                console.error('Error:', error);
                showNotification('❌ Error updating medication');
            }
        }
        
        // Update adherence
        function updateAdherence(adherence) {
            document.getElementById('adherencePercentage').textContent = adherence.percentage + '%';
            document.getElementById('progressFill').style.width = adherence.percentage + '%';
            document.getElementById('adherenceLabel').textContent = 
                `${adherence.taken_doses} of ${adherence.total_doses} doses taken on time`;
        }
        
        // Show notification
        function showNotification(message) {
            const notification = document.createElement('div');
            notification.className = 'notification';
            notification.textContent = message;
            document.body.appendChild(notification);
            
            setTimeout(() => {
                notification.remove();
            }, 3000);
        }
        
        // Check backend
        async function checkBackend() {
            try {
                const response = await fetch(`${API_BASE}/health`);
                const data = await response.json();
                document.getElementById('backend-status').textContent = 
                    `✅ ${data.app} v${data.version} - All Systems Connected`;
            } catch (error) {
                document.getElementById('backend-status').textContent = '⚠️ Backend Offline';
            }
        }
        
        // Initialize
        window.addEventListener('load', () => {
            console.log('KURO All-in-One Application loaded');
            checkBackend();
            loadMedications();
            setInterval(checkBackend, 30000);
            initSpeechRecognition();
        });
        
        // Handle visibility
        document.addEventListener('visibilitychange', () => {
            if (document.hidden && isListening) {
                recognition.stop();
            }
        });
    </script>
</body>
</html>
    '''

# ============================================================================
# MAIN - APPLICATION STARTUP
# ============================================================================

def open_browser():
    """Open browser after delay"""
    time.sleep(3)
    print("\n🌐 Opening KURO in your browser...")
    webbrowser.open('http://localhost:8000')

def main():
    """Main function"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   🏥 KURO ALL-IN-ONE APPLICATION v3.0                     ║
║   Frontend + Backend + Conversational AI                 ║
║   Everything in ONE file!                                ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

✨ What's Included:
   ✅ Complete Frontend (HTML/CSS/JS)
   ✅ Complete Backend (FastAPI)
   ✅ Conversational AI Engine
   ✅ Real Voice Recognition
   ✅ Text-to-Speech
   ✅ Medication Management
   ✅ Adherence Tracking

🚀 Starting integrated server...
🌐 URL: http://localhost:8000
📚 API Docs: http://localhost:8000/docs
❤️  Health: http://localhost:8000/health

💡 Just open ONE link: http://localhost:8000
   Everything works together automatically!

🎤 Voice Commands to Try:
   • "What are my medications?"
   • "When is my next dose?"
   • "How is my adherence?"
   • "Tell me about Metformin"
   • "Hello KURO"

Press Ctrl+C to stop
""")
    
    # Open browser
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Run server
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="warning"
    )

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down KURO All-in-One...")
        print("👋 Thank you for using KURO! Stay healthy!")
