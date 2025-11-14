# 🎤 Agora Voice UI - Complete Guide

**Completion of FLUTTER_AGORA_VOICE_UI.md**

---

## Step 4: Register Provider (10 min)

Update `frontend/lib/main.dart`:

\`\`\`dart
import 'package:provider/provider.dart';
import 'providers/agora_provider.dart';

void main() {
  runApp(
    MultiProvider(
      providers: [
        // Existing providers...
        ChangeNotifierProvider(create: (_) => AgoraProvider()),
      ],
      child: MyApp(),
    ),
  );
}
\`\`\`

---

## Step 5: Launch Agora Voice Screen (10 min)

Add navigation from your home screen or voice assistant button:

\`\`\`dart
Navigator.push(
  context,
  MaterialPageRoute(
    builder: (context) => AgoraVoiceScreen(
      userId: 'user_123',
      channelName: 'medication_channel',
      appId: 'your_agora_app_id', // Get from backend or config
    ),
  ),
);
\`\`\`

---

## Step 6: Environment Configuration (10 min)

Create `.env` file or config:

\`\`\`dart
// lib/config/agora_config.dart
class AgoraConfig {
  static const String appId = String.fromEnvironment(
    'AGORA_APP_ID',
    defaultValue: 'demo_app_id',
  );
}
\`\`\`

---

## 🧪 Testing Checklist

### Basic Functionality:
- [ ] Screen loads correctly
- [ ] Permissions requested
- [ ] Connection indicator shows "connecting"
- [ ] Connection succeeds
- [ ] Connection indicator shows "connected"
- [ ] Transcript displays messages
- [ ] Speaking indicator appears when talking
- [ ] Mute button works
- [ ] Unmute button works
- [ ] End call button works
- [ ] Disconnects properly
- [ ] Returns to previous screen

### Error Handling:
- [ ] Shows error if token fails
- [ ] Shows error if connection fails
- [ ] Handles permission denial gracefully
- [ ] Handles network errors
- [ ] Falls back to button mode if needed

### UI/UX:
- [ ] Large buttons (60x60 dp minimum)
- [ ] High contrast text
- [ ] Clear status indicators
- [ ] Smooth animations
- [ ] Works on small screens
- [ ] Works on large screens
- [ ] Elderly-friendly design

---

## 🐛 Troubleshooting

### Issue: Permission Denied
**Solution**: Check AndroidManifest.xml and Info.plist have correct permissions

### Issue: Connection Fails
**Solution**: 
1. Check backend is running
2. Verify Agora credentials in backend
3. Check network connectivity
4. Try with demo token first

### Issue: No Audio
**Solution**:
1. Check microphone permissions
2. Verify device has working microphone
3. Check mute status
4. Test with another app

### Issue: Token Expired
**Solution**: Tokens expire after 1 hour. Implement token refresh:

\`\`\`dart
// In AgoraProvider
Future<void> refreshToken() async {
  // Get new token
  // Rejoin channel with new token
}
\`\`\`

---

## 🎯 Advanced Features (Optional)

### 1. Add Transcript from Webhook

When backend webhook receives transcript:

\`\`\`dart
// In your webhook handler or polling service
agoraProvider.addUserMessage('What medications do I have?');
agoraProvider.addAssistantMessage('You have 3 medications...');
\`\`\`

### 2. Add Quick Action Buttons

\`\`\`dart
Row(
  children: [
    ElevatedButton(
      onPressed: () => _sendIntent('confirm_dose'),
      child: Text('Confirm Dose'),
    ),
    ElevatedButton(
      onPressed: () => _sendIntent('snooze'),
      child: Text('Snooze'),
    ),
  ],
)
\`\`\`

### 3. Add Voice Visualization

\`\`\`dart
// Use audio_waveforms package
dependencies:
  audio_waveforms: ^1.0.0
\`\`\`

---

## ✅ Completion Checklist

- [ ] AgoraService created
- [ ] AgoraProvider created
- [ ] AgoraVoiceScreen created
- [ ] Permissions configured (Android + iOS)
- [ ] Provider registered in main.dart
- [ ] Navigation added
- [ ] Environment config set up
- [ ] Tested connection
- [ ] Tested mute/unmute
- [ ] Tested end call
- [ ] Tested error handling
- [ ] Tested on real device
- [ ] Large buttons verified
- [ ] High contrast verified
- [ ] Elderly-friendly design verified

---

## 📊 Files Created

\`\`\`
frontend/lib/
├── services/
│   └── agora_service.dart          (200 lines)
├── providers/
│   └── agora_provider.dart         (250 lines)
└── screens/
    └── agora_voice/
        └── agora_voice_screen.dart (350 lines)
\`\`\`

**Total**: 3 files, ~800 lines of code

---

## 🎉 Done!

Your Agora Voice UI is complete! Users can now have real-time voice conversations with the AI assistant.

**Time spent**: 3-4 hours  
**Difficulty**: Medium-Hard  
**Status**: ✅ Complete

**Next**: Localization Guide
