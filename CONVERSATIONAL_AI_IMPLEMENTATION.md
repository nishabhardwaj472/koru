# 🎙️ KURO Conversational AI Implementation

## ✅ Completed Components

### 1. Data Models (`backend/app/models/conversation.py`)
- ✅ User model with allergies, diagnoses, medication history
- ✅ Prescription model with parsed medications
- ✅ Conversation events and sessions
- ✅ Request/Response models for all endpoints
- ✅ Function call schemas for LLM integration
- ✅ Action suggestions with safety flags

### 2. Safety Engine (`backend/app/services/safety_engine.py`)
- ✅ Allergy detection against user profile
- ✅ Drug-drug interaction checks (local + openFDA)
- ✅ Dosage range validation
- ✅ Prior dose comparison and suggestions
- ✅ Escalation logic for unsafe scenarios
- ✅ Confidence scoring for all checks

## 🚧 Next Steps

### 3. Dialogue Manager (In Progress)
File: `backend/app/services/dialogue_manager.py`

Features needed:
- LLM integration (OpenAI with function calling)
- System prompt for elderly-friendly responses
- Context management (user history + conversation)
- Function call orchestration
- Bilingual support (Hindi + English)

### 4. ASR/TTS Service
File: `backend/app/services/asr_tts.py`

Features needed:
- Whisper integration for ASR
- Web Speech API fallback
- TTS generation (Google/ElevenLabs/Browser)
- Audio format conversion
- Base64 encoding/decoding

### 5. API Routes
Files:
- `backend/app/api/v1/endpoints/conversation.py`
- `backend/app/api/v1/endpoints/prescription_ai.py`
- `backend/app/api/v1/endpoints/user_history.py`

Endpoints needed:
- POST /api/v1/prescriptions/upload
- POST /api/v1/conversation/start
- POST /api/v1/conversation/message
- POST /api/v1/user/history
- POST /api/v1/medication/confirm

### 6. Frontend Voice Demo
File: `voice_assistant_demo.html`

Features needed:
- Voice-to-voice interface
- Prescription upload with preview
- Dosage suggestion cards
- Confirmation dialogs
- Real-time transcription
- TTS playback controls

## 📋 Implementation Priority

**Phase 1: Core Backend (Next)**
1. Dialogue Manager with OpenAI integration
2. ASR/TTS Service
3. Conversation API routes
4. Prescription upload endpoint

**Phase 2: Frontend Demo**
1. Voice interface with Web Speech API
2. Prescription upload UI
3. Suggestion cards with confirm/reject
4. Real-time conversation display

**Phase 3: Integration & Testing**
1. End-to-end conversation flow
2. Safety checks integration
3. Error handling
4. Logging and audit trail

## 🔧 Configuration Needed

Environment variables:
\`\`\`env
# OpenAI (for LLM + Whisper)
OPENAI_API_KEY=your_key_here

# Alternative: Hugging Face
HUGGINGFACE_API_KEY=your_key_here

# Google Cloud (for TTS/Vision)
GOOGLE_CLOUD_API_KEY=your_key_here

# Agora (for production voice)
AGORA_APP_ID=your_app_id
AGORA_APP_CERTIFICATE=your_cert
\`\`\`

## 📝 System Prompt (Ready to Use)

\`\`\`
You are KURO, a friendly medication assistant for elderly users in India.

RULES:
1. Speak in SHORT sentences (max 2 lines)
2. Use simple Hindi + English mix (Hinglish) when appropriate
3. ALWAYS check user allergies before suggesting medications
4. If prescribed dose differs from user's prior dose, offer the prior dose as option
5. For safety concerns, REFUSE to advise and recommend contacting doctor
6. Provide actions in JSON format only when needed

SAFETY FIRST:
- Never suggest medications user is allergic to
- Flag major drug interactions immediately
- Warn about unsafe dosages
- Escalate to doctor/family for serious issues

TONE:
- Warm and caring
- Patient and slow-paced
- Respectful of elders
- Clear and simple language
\`\`\`

## 🎯 Function Schemas for OpenAI

\`\`\`python
functions = [
    {
        "name": "check_allergy",
        "description": "Check if user is allergic to a medication",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {"type": "string"},
                "med_name": {"type": "string"}
            },
            "required": ["user_id", "med_name"]
        }
    },
    {
        "name": "check_interaction",
        "description": "Check for drug-drug interactions",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {"type": "string"},
                "med_list": {
                    "type": "array",
                    "items": {"type": "string"}
                }
            },
            "required": ["user_id", "med_list"]
        }
    },
    {
        "name": "suggest_dose",
        "description": "Suggest appropriate dosage based on user history",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {"type": "string"},
                "med_name": {"type": "string"},
                "prescribed_dose": {"type": "number"}
            },
            "required": ["user_id", "med_name", "prescribed_dose"]
        }
    }
]
\`\`\`

## 🔄 Conversation Flow

\`\`\`
1. User uploads prescription image
   ↓
2. OCR extracts medications
   ↓
3. User confirms/edits parsed meds
   ↓
4. System checks:
   - Allergies
   - Interactions
   - Dosage ranges
   - Prior history
   ↓
5. If issues found:
   - Show suggestion cards
   - Explain rationale
   - Offer alternatives
   ↓
6. User confirms or rejects
   ↓
7. System logs decision
   ↓
8. Voice conversation continues
\`\`\`

## 🎨 UI Components Needed

1. **Voice Button** - Large, elderly-friendly
2. **Prescription Upload** - Drag & drop or camera
3. **Suggestion Cards** - Clear options with rationale
4. **Confirmation Modal** - "Are you sure?" dialogs
5. **History Panel** - Show prior doses and allergies
6. **Safety Warnings** - Red alerts for critical issues

## 📊 Testing Scenarios

1. **Allergy Present** - System blocks medication
2. **Drug Interaction** - System warns and suggests alternative
3. **Prior Dose Lower** - System suggests reverting to 50mg
4. **Dose Above Max** - System blocks and escalates
5. **Normal Flow** - System approves and logs

## 🚀 Quick Start (When Complete)

\`\`\`bash
# Install dependencies
pip install openai whisper httpx

# Set environment variables
export OPENAI_API_KEY=your_key

# Run server
python kuro_conversational_ai.py

# Open browser
open http://localhost:8080/voice-demo
\`\`\`

## 📞 API Examples

### Upload Prescription
\`\`\`bash
curl -X POST http://localhost:8080/api/v1/prescriptions/upload \
  -F "file=@prescription.jpg" \
  -F "user_id=user_123"
\`\`\`

### Start Conversation
\`\`\`bash
curl -X POST http://localhost:8080/api/v1/conversation/start \
  -H "Content-Type: application/json" \
  -d '{"user_id":"user_123","language":"hi-IN","prefer_voice":true}'
\`\`\`

### Send Message
\`\`\`bash
curl -X POST http://localhost:8080/api/v1/conversation/message \
  -H "Content-Type: application/json" \
  -d '{
    "session_id":"sess_123",
    "user_id":"user_123",
    "input_text":"What medications should I take?"
  }'
\`\`\`

## 🎉 Status

**Current Progress: 30%**

- ✅ Data models complete
- ✅ Safety engine complete
- ⏳ Dialogue manager (next)
- ⏳ ASR/TTS service (next)
- ⏳ API routes (next)
- ⏳ Frontend demo (next)

**Ready to continue implementation!**

Would you like me to:
1. Complete the Dialogue Manager next?
2. Build the API routes?
3. Create the frontend voice demo?
4. All of the above in sequence?
