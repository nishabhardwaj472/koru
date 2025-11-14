# 🎤 Agora Conversational AI Integration for Kuro

## Overview

Kuro now integrates with **Agora Conversational AI** to provide real-time, multilingual voice conversations optimized for elderly users across India. This enables natural language interactions in 12+ Indian languages with elderly-friendly speech recognition and responses.

## 🌟 Key Features

### **Multilingual Voice Support**
- **12+ Indian Languages:** Hindi, Bengali, Telugu, Tamil, Marathi, Gujarati, Kannada, Malayalam, Punjabi, Odia, Assamese, English
- **Elderly Speech Optimization:** Trained for slower, clearer speech patterns
- **Regional Accent Support:** Understands local pronunciations and dialects
- **Natural Conversations:** Context-aware responses in native language

### **Medication-Specific Intents**
- **Medication Query:** "मुझे क्या दवा लेनी है?" (What medication should I take?)
- **Timing Questions:** "अगली दवा कब है?" (When is my next dose?)
- **Confirmation:** "मैंने दवा ली है" (I took my medicine)
- **Help Requests:** "कैसे लें?" (How to take?)

### **Elderly-Friendly Features**
- **Slow, Clear Speech:** TTS optimized for elderly comprehension
- **Simple Responses:** Concise, easy-to-understand answers
- **Repetition Support:** Can repeat information multiple times
- **Cultural Context:** Appropriate greetings and terminology

## 🚀 Quick Start

### **1. Get Agora Credentials**

Sign up at [Agora.io](https://www.agora.io/) and get:
- App ID
- App Certificate
- API Key (for Conversational AI)

### **2. Configure Environment**

Add to your `.env` file:

\`\`\`bash
# Agora Conversational AI
AGORA_APP_ID=your_app_id_here
AGORA_APP_CERTIFICATE=your_certificate_here
AGORA_API_KEY=your_api_key_here
AGORA_CUSTOMER_ID=your_customer_id
AGORA_CUSTOMER_SECRET=your_customer_secret
\`\`\`

### **3. Start the Backend**

\`\`\`bash
cd backend
python3 -m uvicorn app.main:app --reload
\`\`\`

### **4. Test the API**

\`\`\`bash
# Create a conversation session
curl -X POST "http://localhost:8000/api/v1/conversational-ai/session/create" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user_123",
    "language": "hi",
    "context": {
      "medications": ["Metformin", "Lisinopril"]
    }
  }'

# Process voice input (text for testing)
curl -X POST "http://localhost:8000/api/v1/conversational-ai/voice/process" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user_123",
    "language": "hi",
    "text_input": "मुझे आज कौन सी दवाएं लेनी हैं?",
    "context": {
      "current_time": "8:00 PM"
    }
  }'
\`\`\`

## 📡 API Endpoints

### **Create Conversation Session**

\`\`\`http
POST /api/v1/conversational-ai/session/create
\`\`\`

**Request:**
\`\`\`json
{
  "user_id": "user_123",
  "language": "hi",
  "context": {
    "medications": ["Metformin 500mg", "Lisinopril 10mg"],
    "next_dose_time": "8:00 PM"
  }
}
\`\`\`

**Response:**
\`\`\`json
{
  "status": "success",
  "session": {
    "channel_name": "kuro_user_123_1234567890",
    "user_id": "user_123",
    "language": "hi",
    "locale": "hi-IN",
    "token": "agora_rtc_token_here",
    "app_id": "your_app_id",
    "features": {
      "speech_recognition": true,
      "text_to_speech": true,
      "intent_detection": true,
      "elderly_optimized": true
    }
  },
  "message": "Conversation session created for user user_123 in hi"
}
\`\`\`

### **Process Voice Input**

\`\`\`http
POST /api/v1/conversational-ai/voice/process
\`\`\`

**Request:**
\`\`\`json
{
  "user_id": "user_123",
  "language": "hi",
  "text_input": "मुझे आज कौन सी दवाएं लेनी हैं?",
  "context": {
    "current_time": "8:00 PM"
  }
}
\`\`\`

**Response:**
\`\`\`json
{
  "status": "success",
  "transcription": "मुझे आज कौन सी दवाएं लेनी हैं?",
  "intent": "medication_query",
  "response_text": "आपके पास आज 3 दवाएं हैं: मेटफॉर्मिन 500mg सुबह 8 बजे और रात 8 बजे, लिसिनोप्रिल 10mg सुबह 9 बजे, और विटामिन डी सुबह 9 बजे।",
  "audio_response": "audio_response_hi_1234567890.mp3",
  "language": "hi",
  "confidence": 0.95,
  "timestamp": "2024-01-01T10:00:00Z"
}
\`\`\`

### **Upload Audio File**

\`\`\`http
POST /api/v1/conversational-ai/voice/upload
\`\`\`

**Request:** (multipart/form-data)
- `file`: Audio file (mp3, wav, m4a)
- `user_id`: User identifier
- `language`: Language code

**Response:**
\`\`\`json
{
  "status": "success",
  "filename": "voice_query.mp3",
  "size": 45678,
  "result": {
    "transcription": "...",
    "intent": "medication_query",
    "response_text": "...",
    "audio_response": "..."
  }
}
\`\`\`

### **Get Supported Languages**

\`\`\`http
GET /api/v1/conversational-ai/languages
\`\`\`

**Response:**
\`\`\`json
{
  "status": "success",
  "languages": [
    {"code": "en", "locale": "en-US", "name": "English"},
    {"code": "hi", "locale": "hi-IN", "name": "हिन्दी (Hindi)"},
    {"code": "bn", "locale": "bn-IN", "name": "বাংলা (Bengali)"},
    {"code": "te", "locale": "te-IN", "name": "తెలుగు (Telugu)"},
    {"code": "ta", "locale": "ta-IN", "name": "தமிழ் (Tamil)"}
  ],
  "count": 12
}
\`\`\`

### **Get Analytics**

\`\`\`http
GET /api/v1/conversational-ai/analytics/{user_id}
\`\`\`

**Response:**
\`\`\`json
{
  "status": "success",
  "analytics": {
    "user_id": "user_123",
    "total_conversations": 45,
    "total_duration_minutes": 127,
    "most_used_language": "hi",
    "language_distribution": {
      "hi": 60,
      "en": 30,
      "ta": 10
    },
    "top_intents": [
      {"intent": "medication_query", "count": 20},
      {"intent": "medication_time", "count": 15}
    ],
    "satisfaction_score": 4.5,
    "elderly_friendly_score": 4.8
  }
}
\`\`\`

## 🎯 Use Cases

### **1. Medication Queries**

**User (Hindi):** "मुझे क्या दवा लेनी है?"
**Kuro:** "आपके पास आज 3 दवाएं हैं: मेटफॉर्मिन 500mg सुबह 8 बजे और रात 8 बजे..."

**User (Tamil):** "என்ன மருந்து எடுக்க வேண்டும்?"
**Kuro:** "இன்று உங்களுக்கு 3 மருந்துகள் உள்ளன: மெட்ஃபார்மின் 500mg காலை 8 மணி..."

### **2. Timing Questions**

**User (Bengali):** "পরবর্তী ওষুধ কখন?"
**Kuro:** "আপনার পরবর্তী ওষুধ মেটফরমিন 500mg রাত 8:00টায়। এটি প্রায় 15 মিনিটের মধ্যে।"

### **3. Confirmation**

**User (Telugu):** "నేను మందు తీసుకున్నాను"
**Kuro:** "ధన్యవాదాలు! మీరు 8:05 PM గంటలకు మీ మందు తీసుకున్నారని నేను రికార్డ్ చేసాను।"

### **4. Help Requests**

**User (Gujarati):** "દવા કેવી રીતે લેવી?"
**Kuro:** "તમારી દવા લેવા માટે: 1) પાણી સાથે લો, 2) જો જરૂરી હોય તો ખોરાક લો..."

## 🔧 Integration with Flutter App

### **Add Agora SDK**

Update `pubspec.yaml`:

\`\`\`yaml
dependencies:
  agora_rtc_engine: ^6.3.0
  permission_handler: ^11.1.0
\`\`\`

### **Initialize Agora**

\`\`\`dart
import 'package:agora_rtc_engine/agora_rtc_engine.dart';

class AgoraService {
  late RtcEngine _engine;
  
  Future<void> initialize(String appId) async {
    _engine = createAgoraRtcEngine();
    await _engine.initialize(RtcEngineContext(
      appId: appId,
      channelProfile: ChannelProfileType.channelProfileCommunication,
    ));
    
    // Enable audio
    await _engine.enableAudio();
  }
  
  Future<void> joinChannel(String token, String channelName, int uid) async {
    await _engine.joinChannel(
      token: token,
      channelId: channelName,
      uid: uid,
      options: const ChannelMediaOptions(),
    );
  }
}
\`\`\`

### **Voice Conversation Widget**

\`\`\`dart
class VoiceConversationWidget extends StatefulWidget {
  final String language;
  final String userId;
  
  @override
  _VoiceConversationWidgetState createState() => _VoiceConversationWidgetState();
}

class _VoiceConversationWidgetState extends State<VoiceConversationWidget> {
  bool _isListening = false;
  String _response = '';
  
  Future<void> _startConversation() async {
    setState(() => _isListening = true);
    
    // Create session
    final session = await createConversationSession(
      userId: widget.userId,
      language: widget.language
    );
    
    // Join Agora channel
    await agoraService.joinChannel(
      session['token'],
      session['channel_name'],
      int.parse(widget.userId)
    );
  }
  
  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        ElevatedButton.icon(
          onPressed: _startConversation,
          icon: Icon(Icons.mic, size: 32),
          label: Text(_isListening ? 'Listening...' : 'Start Conversation'),
        ),
        if (_response.isNotEmpty)
          Text(_response, style: TextStyle(fontSize: 20)),
      ],
    );
  }
}
\`\`\`

## 📊 Analytics & Monitoring

### **Track Usage**

\`\`\`python
# Get conversation analytics
analytics = await agora_service.get_conversation_analytics(
    user_id="user_123",
    start_date=datetime(2024, 1, 1),
    end_date=datetime(2024, 1, 31)
)

print(f"Total conversations: {analytics['total_conversations']}")
print(f"Most used language: {analytics['most_used_language']}")
print(f"Satisfaction score: {analytics['satisfaction_score']}")
\`\`\`

### **Monitor Quality**

- **Speech Recognition Accuracy:** Track transcription confidence scores
- **Intent Detection Rate:** Measure correct intent identification
- **Response Time:** Monitor latency for elderly users
- **User Satisfaction:** Collect feedback after conversations

## 🔐 Security Best Practices

### **Token Management**

\`\`\`python
# Generate secure tokens with expiration
token = await agora_service._generate_rtc_token(
    channel_name="kuro_user_123",
    user_id="user_123",
    expiration_seconds=3600  # 1 hour
)
\`\`\`

### **User Authentication**

\`\`\`python
# Verify user before creating session
@router.post("/session/create")
async def create_session(
    request: ConversationSessionRequest,
    current_user: User = Depends(get_current_user)
):
    # Ensure user can only create their own session
    if current_user.id != request.user_id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    session = await agora_service.create_conversation_session(...)
    return session
\`\`\`

## 🎓 Best Practices

### **For Elderly Users**

1. **Slow, Clear Speech:** Configure TTS for slower playback
2. **Simple Responses:** Keep answers concise and direct
3. **Repetition:** Allow users to ask "repeat that" or "say again"
4. **Visual Feedback:** Show transcription on screen
5. **Error Handling:** Gracefully handle misunderstandings

### **For Developers**

1. **Test with Real Users:** Get feedback from elderly users
2. **Monitor Latency:** Keep response time under 2 seconds
3. **Handle Accents:** Train models on regional accents
4. **Fallback Options:** Provide text alternatives
5. **Privacy:** Never store sensitive health data in audio

## 🚀 Production Deployment

### **Scaling Considerations**

- **Concurrent Users:** Agora supports millions of concurrent users
- **Regional Servers:** Use Agora's edge servers for low latency
- **Load Balancing:** Distribute sessions across multiple servers
- **Caching:** Cache common responses for faster delivery

### **Cost Optimization**

- **Session Duration:** Monitor and optimize conversation length
- **Compression:** Use audio compression for bandwidth savings
- **Batch Processing:** Process multiple requests together
- **Free Tier:** Agora offers 10,000 free minutes/month

## 📞 Support

- **Agora Documentation:** https://docs.agora.io/
- **Kuro Issues:** Create GitHub issues for bugs
- **Community:** Join our Discord for discussions

---

**Kuro + Agora** - Making medication management accessible through natural conversations in every Indian language! 🇮🇳🎤
