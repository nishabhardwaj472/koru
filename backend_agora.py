#!/usr/bin/env python3
"""
KURO Backend with Agora Integration
Minimal backend focused on Agora Conversational AI features
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os
import sys

# Add backend to path
sys.path.insert(0, 'backend')

from backend.app.services.agora_conversational_ai import AgoraConversationalAI

app = FastAPI(
    title="KURO API with Agora",
    description="Medication Reminder with Agora Conversational AI",
    version="2.0.0"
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

# Root Endpoints
@app.get("/")
async def root():
    return {
        "message": "🏥 KURO API with Agora Integration",
        "version": "2.0.0",
        "status": "healthy",
        "features": {
            "agora_rtc_tokens": True,
            "agora_conversational_ai": True,
            "multilingual": "12+ Indian languages",
            "elderly_optimized": True
        },
        "agora_config": {
            "app_id": AGORA_APP_ID,
            "languages_supported": len(agora_service.supported_languages)
        }
    }

@app.get("/health")
async def health():
    return {"status": "healthy", "agora": "configured"}

# Agora RTC Token Generation
@app.post("/api/v1/agora/token")
async def generate_token(request: TokenRequest):
    """Generate Agora RTC token for secure channel access"""
    try:
        token_data = agora_service.generate_rtc_token(
            channel_name=request.channel_name,
            uid=request.uid,
            role=request.role,
            expiration_seconds=request.expiration_seconds
        )
        return {
            "success": True,
            **token_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Agora Conversational AI - Agent Lifecycle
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
    """Get status of an agent session"""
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
        return {
            "success": True,
            "count": len(sessions),
            "sessions": sessions
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Agora Conversational AI - Session Management
@app.post("/api/v1/agora/session/create")
async def create_session(user_id: str, language: str = "en"):
    """Create a new conversational AI session"""
    try:
        session = await agora_service.create_conversation_session(
            user_id=user_id,
            language=language
        )
        return {
            "success": True,
            **session
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Language Support
@app.get("/api/v1/agora/languages")
async def get_supported_languages():
    """Get list of supported languages"""
    languages = agora_service.get_supported_languages()
    return {
        "success": True,
        "count": len(languages),
        "languages": languages
    }

if __name__ == "__main__":
    import uvicorn
    
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║       🏥 KURO Backend with Agora Integration 🏥             ║
    ╚══════════════════════════════════════════════════════════════╝
    
    ✅ Agora Features:
    • RTC Token Generation
    • Conversational AI Agent Lifecycle
    • Session Management
    • 12+ Indian Languages
    
    🌐 Starting server...
    📍 URL: http://localhost:8000
    📖 Docs: http://localhost:8000/docs
    
    Press CTRL+C to stop
    """)
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
