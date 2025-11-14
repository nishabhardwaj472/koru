#!/usr/bin/env python3
"""
KURO ENHANCED APPLICATION
Complete medication reminder with ALL features integrated:
- Prescription Scanning (OCR)
- Medication CRUD
- Voice Conversation
- Adherence Tracking
- Agora Integration Ready

Run: python3 kuro_enhanced.py
Open: http://localhost:8000
"""

from fastapi import FastAPI, Request, UploadFile, File, Form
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
import base64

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

class MedicationData(BaseModel):
    name: str
    dosage: str
    frequency: str
    instructions: str
    next_dose: str = "9:00 AM"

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
    
    if any(word in text_lower for word in ["what", "which", "list", "show"]) and \
       any(word in text_lower for word in ["medication", "medicine", "med"]):
        if not meds:
            return "You don't have any medications yet. Would you like to add some?"
        response = f"You have {len(meds)} medications. "
        for med in meds:
            status = "taken today" if med["taken_today"] else f"next at {med['next_dose']}"
            response += f"{med['name']} {med['dosage']}, {status}. "
        return response
    
    elif any(word in text_lower for word in ["next", "when"]):
        upcoming = [m for m in meds if not m["taken_today"]]
        if not upcoming:
            return "Great! You've taken all medications for today!"
        next_med = upcoming[0]
        return f"Your next medication is {next_med['name']} {next_med['dosage']} at {next_med['next_dose']}."
    
    elif any(word in text_lower for word in ["adherence", "compliance", "progress"]):
        adherence = adherence_db.get(user_id, {})
        pct = adherence.get("percentage", 0)
        return f"Your adherence is {pct}%. You've taken {adherence.get('taken_doses', 0)} of {adherence.get('total_doses', 0)} doses. Keep it up!"
    
    elif any(word in text_lower for word in ["hello", "hi", "hey"]):
        return "Hello! I'm KURO, your medication assistant. How can I help you today?"
    
    else:
        return "I can help with: checking medications, next dose times, or adherence tracking. What would you like to know?"

# ============================================================================
# BACKEND - FASTAPI APPLICATION
# ============================================================================

app = FastAPI(title="KURO Enhanced", version="4.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return HTMLResponse(content=get_complete_html())

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "app": "KURO Enhanced",
        "version": "4.0.0",
        "features": ["voice", "ocr", "crud", "adherence", "agora-ready"]
    }

# Voice API
@app.post("/api/voice/query")
async def voice_query(query: VoiceQuery):
    try:
        response_text = process_voice_command(query.text, query.user_id)
        return {
            "success": True,
            "query": query.text,
            "response": response_text
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

# Medications API
@app.get("/api/medications/{user_id}")
async def get_medications(user_id: str):
    meds = medications_db.get(user_id, [])
    return {"success": True, "medications": meds, "count": len(meds)}

@app.post("/api/medications/add")
async def add_medication(user_id: str = Form(...), medication: str = Form(...)):
    try:
        med_data = json.loads(medication)
        if user_id not in medications_db:
            medications_db[user_id] = []
        
        med_data["id"] = f"med_{len(medications_db[user_id]) + 1}"
        med_data["taken_today"] = False
        medications_db[user_id].append(med_data)
        
        return {"success": True, "medication": med_data}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.delete("/api/medications/{med_id}")
async def delete_medication(med_id: str, user_id: str):
    user_meds = medications_db.get(user_id, [])
    for i, med in enumerate(user_meds):
        if med["id"] == med_id:
            deleted = user_meds.pop(i)
            return {"success": True, "message": f"Deleted {deleted['name']}"}
    return {"success": False, "message": "Not found"}

@app.post("/api/medications/taken")
async def mark_medication_taken(data: MedicationTaken):
    user_meds = medications_db.get(data.user_id, [])
    for med in user_meds:
        if med["id"] == data.medication_id:
            med["taken_today"] = True
            adherence = adherence_db.get(data.user_id, {})
            adherence["taken_doses"] = adherence.get("taken_doses", 0) + 1
            adherence["percentage"] = round((adherence["taken_doses"] / adherence["total_doses"]) * 100, 1)
            adherence_db[data.user_id] = adherence
            return {"success": True, "message": f"{med['name']} marked as taken", "adherence": adherence}
    return {"success": False}

# Prescription OCR API
@app.post("/api/prescriptions/upload")
async def upload_prescription(file: UploadFile = File(...), user_id: str = Form("user_123")):
    try:
        image_data = await file.read()
        # Mock OCR - in production, call real OCR service
        extracted_meds = [
            {
                "name": "Aspirin",
                "dosage": "75mg",
                "frequency": "Once daily",
                "instructions": "Take with food",
                "next_dose": "9:00 AM",
                "confidence": 0.95
            }
        ]
        return {"success": True, "extracted_medications": extracted_meds}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/medications/confirm")
async def confirm_medications(user_id: str = Form(...), medications: str = Form(...)):
    try:
        meds_list = json.loads(medications)
        if user_id not in medications_db:
            medications_db[user_id] = []
        
        for med in meds_list:
            med["id"] = f"med_{len(medications_db[user_id]) + 1}"
            med["taken_today"] = False
            medications_db[user_id].append(med)
        
        return {"success": True, "message": f"Added {len(meds_list)} medications"}
    except Exception as e:
        return {"success": False, "error": str(e)}

# Adherence API
@app.get("/api/adherence/{user_id}")
async def get_adherence(user_id: str):
    adherence = adherence_db.get(user_id, {})
    return {"success": True, "adherence": adherence}

# ============================================================================
# FRONTEND - COMPLETE HTML
# ============================================================================

def get_complete_html():
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KURO Enhanced - Complete Medication Manager</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1400px; margin: 0 auto; }
        .header {
            background: white;
            padding: 30px;
            border-radius: 20px;
            text-align: center;
            margin-bottom: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        .header h1 { font-size: 48px; color: #667eea; margin-bottom: 10px; }
        .header p { font-size: 20px; color: #666; }
        .badge {
            display: inline-block;
            background: #4CAF50;
            color: white;
            padding: 6px 12px;
            border-radius: 15px;
            font-size: 12px;
            margin: 5px;
        }
        .main-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }
        .card {
            background: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }
        .card h2 {
            font-size: 24px;
            color: #667eea;
            margin-bottom: 15px;
        }
        .btn {
            padding: 12px 24px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            background: #4CAF50;
            color: white;
            margin: 5px;
            transition: all 0.3s;
        }
        .btn:hover { background: #45a049; transform: translateY(-2px); }
        .btn-secondary { background: #667eea; }
        .btn-danger { background: #f44336; }
        .btn:disabled { background: #ccc; cursor: not-allowed; }
        input, textarea, select {
            width: 100%;
            padding: 10px;
            margin: 8px 0;
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 14px;
        }
        .med-item {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 10px;
            margin: 10px 0;
            border-left: 4px solid #667eea;
        }
        .med-item.taken { border-left-color: #4CAF50; opacity: 0.7; }
        .med-item h3 { font-size: 18px; margin-bottom: 8px; }
        .med-info { font-size: 14px; color: #666; margin: 5px 0; }
        .voice-button {
            width: 100px;
            height: 100px;
            border-radius: 50%;
            background: white;
            border: none;
            font-size: 40px;
            cursor: pointer;
            margin: 15px auto;
            display: block;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        .voice-button.listening { animation: pulse 1s infinite; background: #FFE66D; }
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        .notification {
            position: fixed;
            top: 20px;
            right: 20px;
            background: white;
            padding: 15px 25px;
            border-radius: 10px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.3);
            z-index: 1000;
            animation: slideIn 0.3s;
        }
        @keyframes slideIn {
            from { transform: translateX(400px); opacity: 0; }
            to { transform: translateX(0); opacity: 1; }
        }
        #prescriptionPreview img { max-width: 100%; border-radius: 10px; margin: 10px 0; }
        .extracted-med {
            background: #e3f2fd;
            padding: 10px;
            margin: 8px 0;
            border-radius: 8px;
            border-left: 3px solid #2196F3;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 KURO Enhanced</h1>
            <p>Complete Medication Management System</p>
            <span class="badge">✨ Voice AI</span>
            <span class="badge">📷 OCR Scanning</span>
            <span class="badge">💊 Full CRUD</span>
            <span class="badge">📊 Tracking</span>
        </div>
        
        <div class="main-grid">
            <!-- Voice Assistant -->
            <div class="card" style="background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%); color: white;">
                <h2 style="color: white;">🎤 Voice Assistant</h2>
                <button class="voice-button" id="voiceBtn" onclick="toggleVoice()">🎤</button>
                <div id="voiceStatus" style="text-align: center; margin: 10px 0;">Click to speak</div>
                <div id="voiceTranscript" style="background: rgba(255,255,255,0.2); padding: 10px; border-radius: 8px; min-height: 40px; margin: 10px 0;"></div>
                <div id="voiceResponse" style="background: rgba(255,255,255,0.3); padding: 15px; border-radius: 8px; min-height: 60px;"></div>
            </div>
            
            <!-- Prescription Scanning -->
            <div class="card">
                <h2>📷 Scan Prescription</h2>
                <input type="file" id="prescriptionFile" accept="image/*" capture="camera" style="display:none">
                <button class="btn btn-secondary" onclick="document.getElementById('prescriptionFile').click()">
                    📸 Take Photo / Upload
                </button>
                <div id="prescriptionPreview"></div>
                <div id="extractedMeds"></div>
            </div>
            
            <!-- Add Medication -->
            <div class="card">
                <h2>💊 Add Medication</h2>
                <form id="addMedForm" onsubmit="addMedication(event)">
                    <input type="text" id="medName" placeholder="Medication Name" required>
                    <input type="text" id="medDosage" placeholder="Dosage (e.g., 500mg)" required>
                    <input type="text" id="medFrequency" placeholder="Frequency" required>
                    <textarea id="medInstructions" placeholder="Instructions" rows="2"></textarea>
                    <input type="time" id="medTime" value="09:00">
                    <button type="submit" class="btn">+ Add Medication</button>
                </form>
            </div>
            
            <!-- Adherence -->
            <div class="card" style="text-align: center;">
                <h2>📊 Adherence</h2>
                <div style="font-size: 48px; font-weight: bold; color: #4CAF50; margin: 15px 0;" id="adherencePercentage">85.7%</div>
                <div style="width: 100%; height: 15px; background: #e0e0e0; border-radius: 10px; overflow: hidden;">
                    <div id="progressFill" style="height: 100%; background: #4CAF50; width: 85.7%; transition: width 1s;"></div>
                </div>
                <div id="adherenceLabel" style="margin-top: 10px; color: #666;">12 of 14 doses taken</div>
            </div>
        </div>
        
        <!-- Medications List -->
        <div class="card">
            <h2>💊 Your Medications</h2>
            <div id="medicationList"></div>
        </div>
    </div>

    <script>
        const API_BASE = window.location.origin;
        const USER_ID = 'user_123';
        let recognition = null;
        let synthesis = window.speechSynthesis;
        let isListening = false;
        
        // Initialize
        window.addEventListener('load', () => {
            checkBackend();
            loadMedications();
            initSpeechRecognition();
        });
        
        // Speech Recognition
        function initSpeechRecognition() {
            if ('webkitSpeechRecognition' in window) {
                const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                recognition = new SpeechRecognition();
                recognition.continuous = false;
                recognition.interimResults = true;
                
                recognition.onstart = () => {
                    isListening = true;
                    document.getElementById('voiceBtn').classList.add('listening');
                    document.getElementById('voiceStatus').textContent = '🎤 Listening...';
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
                
                recognition.onend = () => {
                    isListening = false;
                    document.getElementById('voiceBtn').classList.remove('listening');
                    document.getElementById('voiceStatus').textContent = 'Click to speak';
                };
            }
        }
        
        function toggleVoice() {
            if (!recognition) {
                alert('Voice not supported. Use Chrome/Edge/Safari.');
                return;
            }
            if (isListening) {
                recognition.stop();
            } else {
                recognition.start();
            }
        }
        
        async function processVoiceCommand(text) {
            const response = await fetch(`${API_BASE}/api/voice/query`, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({text, user_id: USER_ID})
            });
            const data = await response.json();
            if (data.success) {
                document.getElementById('voiceResponse').textContent = data.response;
                speakResponse(data.response);
            }
        }
        
        function speakResponse(text) {
            synthesis.cancel();
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.rate = 0.9;
            synthesis.speak(utterance);
        }
        
        // Prescription Scanning
        document.getElementById('prescriptionFile').addEventListener('change', async (e) => {
            const file = e.target.files[0];
            if (!file) return;
            
            const reader = new FileReader();
            reader.onload = (e) => {
                document.getElementById('prescriptionPreview').innerHTML = `
                    <img src="${e.target.result}">
                    <p>Processing...</p>
                `;
            };
            reader.readAsDataURL(file);
            
            const formData = new FormData();
            formData.append('file', file);
            formData.append('user_id', USER_ID);
            
            const response = await fetch(`${API_BASE}/api/prescriptions/upload`, {
                method: 'POST',
                body: formData
            });
            const data = await response.json();
            
            if (data.success) {
                displayExtractedMedications(data.extracted_medications);
            }
        });
        
        function displayExtractedMedications(meds) {
            const html = `
                <h3>Extracted Medications:</h3>
                ${meds.map(med => `
                    <div class="extracted-med">
                        <strong>${med.name} ${med.dosage}</strong><br>
                        ${med.frequency} - ${med.instructions}<br>
                        <small>Confidence: ${(med.confidence * 100).toFixed(0)}%</small>
                    </div>
                `).join('')}
                <button class="btn" onclick='confirmMedications(${JSON.stringify(meds)})'>
                    ✓ Confirm & Add All
                </button>
            `;
            document.getElementById('extractedMeds').innerHTML = html;
        }
        
        async function confirmMedications(meds) {
            const formData = new FormData();
            formData.append('user_id', USER_ID);
            formData.append('medications', JSON.stringify(meds));
            
            const response = await fetch(`${API_BASE}/api/medications/confirm`, {
                method: 'POST',
                body: formData
            });
            
            if (response.ok) {
                showNotification('✅ Medications added!');
                loadMedications();
                document.getElementById('extractedMeds').innerHTML = '';
                document.getElementById('prescriptionPreview').innerHTML = '';
            }
        }
        
        // Add Medication
        async function addMedication(event) {
            event.preventDefault();
            
            const medication = {
                name: document.getElementById('medName').value,
                dosage: document.getElementById('medDosage').value,
                frequency: document.getElementById('medFrequency').value,
                instructions: document.getElementById('medInstructions').value,
                next_dose: document.getElementById('medTime').value
            };
            
            const formData = new FormData();
            formData.append('user_id', USER_ID);
            formData.append('medication', JSON.stringify(medication));
            
            const response = await fetch(`${API_BASE}/api/medications/add`, {
                method: 'POST',
                body: formData
            });
            
            if (response.ok) {
                showNotification('✅ Medication added!');
                document.getElementById('addMedForm').reset();
                loadMedications();
            }
        }
        
        // Load Medications
        async function loadMedications() {
            const response = await fetch(`${API_BASE}/api/medications/${USER_ID}`);
            const data = await response.json();
            if (data.success) {
                displayMedications(data.medications);
            }
        }
        
        function displayMedications(medications) {
            const list = document.getElementById('medicationList');
            if (medications.length === 0) {
                list.innerHTML = '<p style="color: #666;">No medications yet. Add one above!</p>';
                return;
            }
            
            list.innerHTML = medications.map(med => `
                <div class="med-item ${med.taken_today ? 'taken' : ''}">
                    <h3>💊 ${med.name} ${med.dosage}</h3>
                    <div class="med-info">${med.instructions} • ${med.frequency}</div>
                    <div class="med-info">${med.taken_today ? '✅ Taken today' : `⏰ Next: ${med.next_dose}`}</div>
                    <button class="btn" onclick="markTaken('${med.id}')" ${med.taken_today ? 'disabled' : ''}>
                        ✓ Mark Taken
                    </button>
                    <button class="btn btn-danger" onclick="deleteMedication('${med.id}')">
                        🗑️ Delete
                    </button>
                </div>
            `).join('');
        }
        
        async function markTaken(medId) {
            const response = await fetch(`${API_BASE}/api/medications/taken`, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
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
        }
        
        async function deleteMedication(medId) {
            if (!confirm('Delete this medication?')) return;
            
            const response = await fetch(`${API_BASE}/api/medications/${medId}?user_id=${USER_ID}`, {
                method: 'DELETE'
            });
            
            if (response.ok) {
                showNotification('✅ Medication deleted');
                loadMedications();
            }
        }
        
        function updateAdherence(adherence) {
            document.getElementById('adherencePercentage').textContent = adherence.percentage + '%';
            document.getElementById('progressFill').style.width = adherence.percentage + '%';
            document.getElementById('adherenceLabel').textContent = 
                `${adherence.taken_doses} of ${adherence.total_doses} doses taken`;
        }
        
        function showNotification(message) {
            const notification = document.createElement('div');
            notification.className = 'notification';
            notification.textContent = message;
            document.body.appendChild(notification);
            setTimeout(() => notification.remove(), 3000);
        }
        
        async function checkBackend() {
            try {
                const response = await fetch(`${API_BASE}/health`);
                const data = await response.json();
                console.log('Backend:', data);
            } catch (error) {
                console.error('Backend offline');
            }
        }
    </script>
</body>
</html>
    '''

# ============================================================================
# MAIN
# ============================================================================

def open_browser():
    time.sleep(2)
    webbrowser.open('http://localhost:8000')

def main():
    print("""
╔═══════════════════════════════════════════════════════════╗
║   🏥 KURO ENHANCED v4.0                                   ║
║   Complete Medication Management System                  ║
╚═══════════════════════════════════════════════════════════╝

✨ Features:
   ✅ Voice Assistant (Speech Recognition + TTS)
   ✅ Prescription Scanning (OCR Ready)
   ✅ Full Medication CRUD (Add/Delete)
   ✅ Adherence Tracking
   ✅ Real-time Updates

🚀 Starting server...
🌐 URL: http://localhost:8000
📚 API Docs: http://localhost:8000/docs

Press Ctrl+C to stop
""")
    
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="warning")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down KURO Enhanced...")
        print("👋 Thank you for using KURO!")
