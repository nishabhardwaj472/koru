#!/usr/bin/env python3
"""
KURO SIMPLE - Fast Loading Medication Assistant
"""

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="KURO Simple")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple database
medications_db = {
    "user_123": [
        {
            "id": "med_1",
            "name": "Metformin",
            "dosage": "500mg",
            "frequency": "Twice daily",
            "instructions": "Take with meals",
            "times": ["8:00 AM", "8:00 PM"],
            "taken_today": False
        },
        {
            "id": "med_2",
            "name": "Aspirin",
            "dosage": "50mg",
            "frequency": "Once daily",
            "instructions": "Take in morning",
            "times": ["9:00 AM"],
            "taken_today": True
        }
    ]
}

class VoiceQuery(BaseModel):
    text: str
    user_id: str = "user_123"

@app.get("/")
async def root():
    return HTMLResponse(content=get_html())

@app.get("/api/medications/{user_id}")
async def get_medications(user_id: str):
    meds = medications_db.get(user_id, [])
    return {"success": True, "medications": meds}

@app.post("/api/voice/query")
async def voice_query(query: VoiceQuery):
    text_lower = query.text.lower()
    meds = medications_db.get(query.user_id, [])
    
    if any(word in text_lower for word in ["medication", "medicine", "med", "दवा"]):
        response = f"You have {len(meds)} medications: "
        for med in meds:
            status = "taken" if med["taken_today"] else f"next at {med['times'][0]}"
            response += f"{med['name']} {med['dosage']} ({status}), "
        response = response.rstrip(", ")
    elif any(word in text_lower for word in ["hello", "hi", "namaste"]):
        response = "🙏 Namaste! I'm KURO. I can help with medications and schedules."
    else:
        response = "I can help with: medications, schedules, and more. What would you like to know?"
    
    return {"success": True, "response": response, "warnings": [], "actions": []}

@app.post("/api/medications/taken")
async def mark_taken(user_id: str = Form(...), med_id: str = Form(...)):
    user_meds = medications_db.get(user_id, [])
    for med in user_meds:
        if med["id"] == med_id:
            med["taken_today"] = True
            return {"success": True, "message": f"{med['name']} marked as taken"}
    return {"success": False, "message": "Medication not found"}

def get_html():
    return """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KURO - Medication Assistant</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1000px; margin: 0 auto; }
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
        }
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
            background: #4CAF50;
            color: white;
            margin: 5px;
        }
        .btn:hover { background: #45a049; }
        .btn-primary { background: #667eea; }
        .btn-primary:hover { background: #5568d3; }
        .voice-btn {
            width: 100px;
            height: 100px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea, #764ba2);
            border: none;
            font-size: 40px;
            cursor: pointer;
            margin: 20px auto;
            display: block;
        }
        .voice-btn:hover { transform: scale(1.1); }
        .med-item {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 10px;
            margin: 10px 0;
            border-left: 5px solid #667eea;
        }
        .med-item.taken { border-left-color: #4CAF50; opacity: 0.7; }
        #voiceResponse {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 10px;
            margin-top: 10px;
            min-height: 60px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 KURO</h1>
            <p>Your Medication Assistant</p>
        </div>
        
        <div class="card">
            <h2>🎤 Voice Assistant</h2>
            <button class="voice-btn" onclick="startVoice()">🎙️</button>
            <div style="text-align: center;">
                <button class="btn btn-primary" onclick="startVoice()">🎤 Speak</button>
                <button class="btn btn-primary" onclick="askQuestion()">💬 Type</button>
            </div>
            <div id="voiceStatus" style="text-align: center; margin: 10px 0; color: #666;"></div>
            <div id="voiceResponse">
                <em>🎤 Try: "What medications do I have?"</em>
            </div>
        </div>
        
        <div class="card">
            <h2>💊 My Medications</h2>
            <div id="medList">Loading...</div>
        </div>
    </div>
    
    <script>
        const USER_ID = 'user_123';
        
        // Load medications on page load
        document.addEventListener('DOMContentLoaded', function() {
            loadMeds();
        });
        
        function startVoice() {
            const status = document.getElementById('voiceStatus');
            
            if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
                const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                const recognition = new SpeechRecognition();
                
                recognition.lang = 'en-US';
                recognition.continuous = false;
                recognition.interimResults = false;
                
                status.textContent = '🎤 Listening... Speak now!';
                status.style.color = '#4CAF50';
                
                recognition.onresult = function(event) {
                    const transcript = event.results[0][0].transcript;
                    status.textContent = 'You said: "' + transcript + '"';
                    processVoiceQuery(transcript);
                };
                
                recognition.onerror = function(event) {
                    status.textContent = '❌ Voice error. Try typing instead.';
                    status.style.color = '#f44336';
                };
                
                recognition.start();
            } else {
                alert('Voice not supported. Use Chrome or click Type button.');
                askQuestion();
            }
        }
        
        function askQuestion() {
            const q = prompt('Ask me anything!\\n\\nExamples:\\n• What medications do I have?\\n• Show my schedule');
            if (q) {
                document.getElementById('voiceStatus').textContent = 'You asked: "' + q + '"';
                processVoiceQuery(q);
            }
        }
        
        function processVoiceQuery(text) {
            fetch('/api/voice/query', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({text: text, user_id: USER_ID})
            })
            .then(r => r.json())
            .then(data => {
                document.getElementById('voiceResponse').innerHTML = '<strong>🤖 Response:</strong><br>' + data.response;
                
                // Text-to-Speech
                if ('speechSynthesis' in window) {
                    const utterance = new SpeechSynthesisUtterance(data.response);
                    utterance.lang = 'en-US';
                    utterance.rate = 0.85;
                    speechSynthesis.speak(utterance);
                }
            })
            .catch(err => {
                document.getElementById('voiceResponse').innerHTML = '❌ Error: ' + err.message;
            });
        }
        
        async function loadMeds() {
            try {
                const r = await fetch('/api/medications/' + USER_ID);
                const data = await r.json();
                const list = document.getElementById('medList');
                list.innerHTML = '';
                
                if (data.medications.length === 0) {
                    list.innerHTML = '<p>No medications yet.</p>';
                    return;
                }
                
                data.medications.forEach(med => {
                    const div = document.createElement('div');
                    div.className = 'med-item' + (med.taken_today ? ' taken' : '');
                    div.innerHTML = `
                        <h3>${med.taken_today ? '✅' : '⏰'} ${med.name}</h3>
                        <div>💊 ${med.dosage} - ${med.frequency}</div>
                        <div>📝 ${med.instructions}</div>
                        <div>⏰ Times: ${med.times.join(', ')}</div>
                        ${!med.taken_today ? 
                            '<button class="btn" onclick="markTaken(\\''+med.id+'\\')">✓ Mark Taken</button>' : 
                            '<span style="color: #4CAF50;">✓ Taken Today</span>'}
                    `;
                    list.appendChild(div);
                });
            } catch (err) {
                document.getElementById('medList').innerHTML = '❌ Error loading medications: ' + err.message;
            }
        }
        
        async function markTaken(medId) {
            const fd = new FormData();
            fd.append('user_id', USER_ID);
            fd.append('med_id', medId);
            await fetch('/api/medications/taken', {method: 'POST', body: fd});
            loadMeds();
            alert('✅ Medication marked as taken!');
        }
    </script>
</body>
</html>"""

if __name__ == "__main__":
    print("""
    🏥 KURO SIMPLE - Fast Loading Version
    
    ✅ Features:
    • 🎤 Voice Assistant
    • 💊 Medication Management
    • 🗣️ Text-to-Speech Responses
    
    📍 URL: http://localhost:8080
    """)
    
    uvicorn.run(app, host="0.0.0.0", port=8080, log_level="info")
