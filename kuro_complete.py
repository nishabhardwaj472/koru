#!/usr/bin/env python3
"""
KURO Complete Application with Real Voice Conversation
Production-ready medication reminder system
"""

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn
import webbrowser
import threading
import time
from datetime import datetime
from typing import Optional, List
import json

# Create FastAPI app
app = FastAPI(
    title="KURO Medication Reminder System",
    description="AI-powered medication reminder with voice conversation",
    version="2.0.0"
)

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class VoiceQuery(BaseModel):
    text: str
    user_id: Optional[str] = "user_123"

class MedicationTaken(BaseModel):
    medication_id: str
    user_id: str
    timestamp: Optional[str] = None

# In-memory data store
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

# Voice conversation logic
def process_voice_command(text: str, user_id: str) -> str:
    """Process voice commands and return appropriate responses"""
    text_lower = text.lower()
    
    # Get user medications
    meds = medications_db.get(user_id, [])
    
    # Medication list query
    if any(word in text_lower for word in ["what", "which", "list", "show", "tell"]) and \
       any(word in text_lower for word in ["medication", "medicine", "med", "pill", "drug"]):
        if not meds:
            return "You don't have any medications registered yet."
        
        response = f"You have {len(meds)} medications. "
        for med in meds:
            status = "already taken today" if med["taken_today"] else f"next dose at {med['next_dose']}"
            response += f"{med['name']} {med['dosage']}, {status}. "
        return response
    
    # Next dose query
    elif any(word in text_lower for word in ["next", "when", "time"]) and \
         any(word in text_lower for word in ["dose", "medication", "medicine", "pill"]):
        upcoming = [m for m in meds if not m["taken_today"]]
        if not upcoming:
            return "You've taken all your medications for today. Great job!"
        
        next_med = upcoming[0]
        return f"Your next medication is {next_med['name']} {next_med['dosage']} at {next_med['next_dose']}. {next_med['instructions']}."
    
    # Adherence query
    elif any(word in text_lower for word in ["adherence", "compliance", "how am i doing", "progress"]):
        adherence = adherence_db.get(user_id, {})
        pct = adherence.get("percentage", 0)
        taken = adherence.get("taken_doses", 0)
        total = adherence.get("total_doses", 0)
        
        if pct >= 90:
            feedback = "Excellent work!"
        elif pct >= 80:
            feedback = "You're doing great!"
        elif pct >= 70:
            feedback = "Good job, keep it up!"
        else:
            feedback = "Let's try to improve."
        
        return f"Your adherence is {pct}%. You've taken {taken} out of {total} doses on time. {feedback}"
    
    # Specific medication query
    elif any(med["name"].lower() in text_lower for med in meds):
        for med in meds:
            if med["name"].lower() in text_lower:
                status = "You've already taken this today" if med["taken_today"] else f"Your next dose is at {med['next_dose']}"
                return f"{med['name']} {med['dosage']}. {med['instructions']}. {med['frequency']}. {status}."
    
    # Help query
    elif any(word in text_lower for word in ["help", "what can you do", "commands"]):
        return "I can help you with: checking your medications, telling you when your next dose is, tracking your adherence, and answering questions about specific medications. Just ask me naturally!"
    
    # Greeting
    elif any(word in text_lower for word in ["hello", "hi", "hey", "good morning", "good evening"]):
        return "Hello! I'm KURO, your medication reminder assistant. How can I help you today?"
    
    # Thank you
    elif any(word in text_lower for word in ["thank", "thanks"]):
        return "You're welcome! I'm here to help you stay healthy."
    
    # Default response
    else:
        return "I'm not sure I understood that. You can ask me about your medications, next doses, or adherence. Try saying 'What are my medications?' or 'When is my next dose?'"

# API Endpoints
@app.get("/")
async def root():
    return {
        "app": "KURO Medication Reminder System",
        "version": "2.0.0",
        "status": "running",
        "ui": "/ui",
        "docs": "/docs"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "app": "KURO",
        "version": "2.0.0",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/voice/query")
async def voice_query(query: VoiceQuery):
    """Process voice query and return response"""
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
            "response": "Sorry, I encountered an error processing your request."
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
            
            # Update adherence
            adherence = adherence_db.get(data.user_id, {})
            adherence["taken_doses"] = adherence.get("taken_doses", 0) + 1
            adherence["percentage"] = round((adherence["taken_doses"] / adherence["total_doses"]) * 100, 1)
            adherence_db[data.user_id] = adherence
            
            return {
                "success": True,
                "message": f"{med['name']} marked as taken",
                "adherence": adherence
            }
    
    return {
        "success": False,
        "message": "Medication not found"
    }

@app.get("/api/adherence/{user_id}")
async def get_adherence(user_id: str):
    """Get user adherence data"""
    adherence = adherence_db.get(user_id, {})
    return {
        "success": True,
        "user_id": user_id,
        "adherence": adherence
    }

@app.get("/ui", response_class=HTMLResponse)
async def serve_ui():
    """Serve the main UI"""
    try:
        with open("kuro_ui.html", "r") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>UI file not found</h1>", status_code=404)

def open_browser():
    """Open browser after delay"""
    time.sleep(3)
    print("\n🌐 Opening KURO in your browser...")
    webbrowser.open('http://localhost:8000/ui')

def main():
    """Main function to run the app"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   🏥 KURO MEDICATION REMINDER SYSTEM v2.0                 ║
║   Complete Application with Real Voice Conversation      ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

✨ Features:
   • Real voice recognition (speak naturally)
   • Text-to-speech responses
   • Medication tracking
   • Adherence monitoring
   • Elderly-friendly interface

🌐 Starting server...
📱 Web UI: http://localhost:8000/ui
📚 API Docs: http://localhost:8000/docs
❤️  Health: http://localhost:8000/health

💡 Voice Commands to Try:
   • "What are my medications?"
   • "When is my next dose?"
   • "How is my adherence?"
   • "Tell me about Metformin"

Press Ctrl+C to stop
""")
    
    # Open browser in background
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Run the server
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
        print("\n\n🛑 Shutting down KURO...")
        print("👋 Thank you for using KURO! Stay healthy!")
