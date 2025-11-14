# Speech Recognition and Text-to-Speech Service Guide

## Overview

The Speech Service provides comprehensive voice interaction capabilities for Kuro, optimized for elderly users with multilingual support across 10+ Indian languages.

## Features

### ✅ Speech Recognition (STT)
- **Google Cloud Speech-to-Text** integration
- **Elderly-optimized** recognition with enhanced accuracy
- **Medical vocabulary** boosting for better medication name recognition
- **Multilingual support**: English, Hindi, Bengali, Tamil, Telugu, Marathi, Gujarati, Kannada, Malayalam, Punjabi
- **Code-switching support** for mixed language conversations (common in India)
- **Fallback mode** for testing without Google Cloud credentials

### ✅ Text-to-Speech (TTS)
- **Google Cloud Text-to-Speech** integration
- **Slower speech rate** (0.85x) for elderly users
- **Increased volume** (+2dB) for better audibility
- **Natural-sounding voices** in all supported languages
- **Female voices** by default (configurable)
- **MP3 audio format** for compatibility

### ✅ Medication Reminders
- **Pre-built reminder templates** in multiple languages
- **Medication-specific audio** generation
- **Clear instructions** for elderly users
- **Confirmation prompts** included

## Supported Languages

| Code | Language | Locale | Voice |
|------|----------|--------|-------|
| `en` | English | en-US | en-US-Standard-A |
| `hi` | Hindi | hi-IN | hi-IN-Standard-A |
| `bn` | Bengali | bn-IN | bn-IN-Standard-A |
| `ta` | Tamil | ta-IN | ta-IN-Standard-A |
| `te` | Telugu | te-IN | te-IN-Standard-A |
| `mr` | Marathi | mr-IN | mr-IN-Standard-A |
| `gu` | Gujarati | gu-IN | gu-IN-Standard-A |
| `kn` | Kannada | kn-IN | kn-IN-Standard-A |
| `ml` | Malayalam | ml-IN | ml-IN-Standard-A |
| `pa` | Punjabi | pa-IN | pa-IN-Standard-A |

## API Endpoints

### 1. Speech Recognition

#### POST `/api/v1/speech/recognize`

Convert audio to text.

**Request:**
\`\`\`json
{
  "audio_base64": "base64_encoded_audio_data",
  "language": "en",
  "audio_format": "LINEAR16",
  "sample_rate": 16000
}
\`\`\`

**Response:**
\`\`\`json
{
  "status": "success",
  "transcript": "What medications do I need to take today?",
  "confidence": 0.95,
  "language": "en",
  "success": true,
  "timestamp": "2024-11-12T10:30:00Z"
}
\`\`\`

#### POST `/api/v1/speech/recognize/file`

Upload audio file for recognition.

**Form Data:**
- `file`: Audio file (WAV, MP3, FLAC)
- `language`: Language code (default: 'en')
- `audio_format`: Audio format (default: 'LINEAR16')
- `sample_rate`: Sample rate in Hz (default: 16000)

### 2. Text-to-Speech

#### POST `/api/v1/speech/synthesize`

Convert text to speech (returns base64 audio).

**Request:**
\`\`\`json
{
  "text": "It's time to take your medication",
  "language": "en",
  "slow_speech": true,
  "voice_gender": "FEMALE"
}
\`\`\`

**Response:**
\`\`\`json
{
  "status": "success",
  "audio_base64": "base64_encoded_audio",
  "audio_format": "mp3",
  "language": "en",
  "text": "It's time to take your medication",
  "success": true,
  "timestamp": "2024-11-12T10:30:00Z"
}
\`\`\`

#### POST `/api/v1/speech/synthesize/audio`

Convert text to speech (returns raw MP3 audio).

**Request:** Same as above

**Response:** MP3 audio file (Content-Type: audio/mpeg)

### 3. Medication Reminders

#### POST `/api/v1/speech/reminder/create`

Create medication reminder audio (returns base64).

**Request:**
\`\`\`json
{
  "medication_name": "Metformin",
  "dosage": "500mg",
  "language": "en"
}
\`\`\`

**Response:**
\`\`\`json
{
  "status": "success",
  "medication_name": "Metformin",
  "dosage": "500mg",
  "language": "en",
  "audio_base64": "base64_encoded_audio",
  "audio_format": "mp3"
}
\`\`\`

#### POST `/api/v1/speech/reminder/create/audio`

Create medication reminder (returns raw MP3 audio).

### 4. Utility Endpoints

#### GET `/api/v1/speech/languages`

Get list of supported languages.

**Response:**
\`\`\`json
{
  "status": "success",
  "languages": [
    {
      "code": "en",
      "locale": "en-US",
      "voice": "en-US-Standard-A"
    },
    ...
  ],
  "count": 10
}
\`\`\`

#### GET `/api/v1/speech/health`

Health check for speech service.

**Response:**
\`\`\`json
{
  "status": "healthy",
  "service": "speech_recognition_tts",
  "google_cloud_enabled": true,
  "features": {
    "speech_to_text": true,
    "text_to_speech": true,
    "multilingual": true,
    "elderly_optimized": true,
    "medication_reminders": true
  },
  "supported_languages": 10
}
\`\`\`

## Usage Examples

### Python Client

\`\`\`python
import requests
import base64

# Speech Recognition
with open('audio.wav', 'rb') as f:
    audio_data = f.read()
    audio_base64 = base64.b64encode(audio_data).decode()

response = requests.post(
    'http://localhost:8000/api/v1/speech/recognize',
    json={
        'audio_base64': audio_base64,
        'language': 'hi',
        'audio_format': 'LINEAR16'
    }
)

result = response.json()
print(f"Transcript: {result['transcript']}")
print(f"Confidence: {result['confidence']}")

# Text-to-Speech
response = requests.post(
    'http://localhost:8000/api/v1/speech/synthesize/audio',
    json={
        'text': 'अपनी दवा लेने का समय हो गया है',
        'language': 'hi',
        'slow_speech': True
    }
)

with open('reminder.mp3', 'wb') as f:
    f.write(response.content)

# Medication Reminder
response = requests.post(
    'http://localhost:8000/api/v1/speech/reminder/create/audio',
    json={
        'medication_name': 'Metformin',
        'dosage': '500mg',
        'language': 'en'
    }
)

with open('medication_reminder.mp3', 'wb') as f:
    f.write(response.content)
\`\`\`

### JavaScript/Flutter Client

\`\`\`javascript
// Speech Recognition
const audioBlob = await recordAudio();
const audioBase64 = await blobToBase64(audioBlob);

const response = await fetch('/api/v1/speech/recognize', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    audio_base64: audioBase64,
    language: 'en',
    audio_format: 'LINEAR16'
  })
});

const result = await response.json();
console.log('Transcript:', result.transcript);

// Text-to-Speech
const ttsResponse = await fetch('/api/v1/speech/synthesize/audio', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    text: "It's time to take your medication",
    language: 'en',
    slow_speech: true
  })
});

const audioBlob = await ttsResponse.blob();
const audioUrl = URL.createObjectURL(audioBlob);
const audio = new Audio(audioUrl);
audio.play();
\`\`\`

## Configuration

### Environment Variables

\`\`\`bash
# Google Cloud Configuration
GOOGLE_APPLICATION_CREDENTIALS=/path/to/credentials.json
GOOGLE_CLOUD_PROJECT_ID=your-project-id

# Optional: API Keys (if not using service account)
GOOGLE_SPEECH_API_KEY=your-speech-api-key
GOOGLE_TTS_API_KEY=your-tts-api-key
\`\`\`

### Google Cloud Setup

1. **Create a Google Cloud Project**
   \`\`\`bash
   gcloud projects create kuro-medication-app
   \`\`\`

2. **Enable APIs**
   \`\`\`bash
   gcloud services enable speech.googleapis.com
   gcloud services enable texttospeech.googleapis.com
   \`\`\`

3. **Create Service Account**
   \`\`\`bash
   gcloud iam service-accounts create kuro-speech-service
   \`\`\`

4. **Grant Permissions**
   \`\`\`bash
   gcloud projects add-iam-policy-binding kuro-medication-app \
     --member="serviceAccount:kuro-speech-service@kuro-medication-app.iam.gserviceaccount.com" \
     --role="roles/speech.client"
   
   gcloud projects add-iam-policy-binding kuro-medication-app \
     --member="serviceAccount:kuro-speech-service@kuro-medication-app.iam.gserviceaccount.com" \
     --role="roles/texttospeech.client"
   \`\`\`

5. **Download Credentials**
   \`\`\`bash
   gcloud iam service-accounts keys create credentials.json \
     --iam-account=kuro-speech-service@kuro-medication-app.iam.gserviceaccount.com
   \`\`\`

6. **Set Environment Variable**
   \`\`\`bash
   export GOOGLE_APPLICATION_CREDENTIALS=/path/to/credentials.json
   \`\`\`

## Testing

### Run Demo Script

\`\`\`bash
python3 test_speech_demo.py
\`\`\`

This will test:
- ✅ Speech recognition in English and Hindi
- ✅ Text-to-speech in multiple languages
- ✅ Medication reminder creation
- ✅ Multilingual support
- ✅ Elderly-optimized features

### Run Unit Tests

\`\`\`bash
cd backend
python -m pytest tests/test_speech_service.py -v
\`\`\`

## Elderly-Optimized Features

### 1. Slower Speech Rate
- Default: 0.85x speed (15% slower)
- Configurable via `slow_speech` parameter
- Improves comprehension for elderly users

### 2. Enhanced Volume
- +2dB volume boost
- Better audibility for users with hearing difficulties

### 3. Medical Vocabulary Boosting
- 15x boost for medication names
- Common medical terms prioritized
- Reduces recognition errors

### 4. Clear Voice Selection
- Female voices by default (generally clearer)
- Natural-sounding, not robotic
- Optimized for mobile/headphone playback

### 5. Code-Switching Support
- Handles mixed English-Hindi conversations
- Common in Indian elderly population
- Automatic language detection

## Performance Considerations

### Latency
- **Speech Recognition**: ~2-3 seconds for 10-second audio
- **Text-to-Speech**: ~1-2 seconds for typical reminder
- **Medication Reminder**: ~1-2 seconds

### Audio Formats
- **Input**: LINEAR16, MP3, FLAC, WAV, OGG_OPUS
- **Output**: MP3 (best compatibility)
- **Sample Rate**: 16000 Hz (recommended)

### Caching
- Consider caching common medication reminders
- Pre-generate frequently used phrases
- Reduces API calls and latency

## Error Handling

The service includes comprehensive error handling:

1. **Empty Audio**: Returns error with clear message
2. **Invalid Language**: Falls back to English
3. **API Failures**: Automatic fallback to mock mode
4. **Network Issues**: Graceful degradation

## Next Steps

After completing Task 3.1, proceed to:
- **Task 3.2**: Build Dialogflow chatbot integration
- **Task 3.3**: Create voice interaction API endpoints

## Support

For issues or questions:
- Check logs for detailed error messages
- Verify Google Cloud credentials
- Test with mock mode first
- Review API documentation

---

**Status**: ✅ Task 3.1 Complete - Speech Recognition and TTS Service Ready!
