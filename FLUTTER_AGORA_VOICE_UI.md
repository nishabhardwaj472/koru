# 🎤 Flutter Agora Voice UI Implementation

**Time**: 3-4 hours  
**Difficulty**: Medium-Hard  
**Backend API**: ✅ Ready

---

## 📋 What You're Building

A real-time voice conversation screen that:
- Connects to Agora RTC for voice calls
- Displays live transcripts
- Shows connection status
- Has large, elderly-friendly controls
- Handles errors gracefully
- Falls back to button mode if connection fails

---

## 🎯 Prerequisites

### Step 1: Add Agora Package

Update `frontend/pubspec.yaml`:

\`\`\`yaml
dependencies:
  flutter:
    sdk: flutter
  
  # Existing dependencies
  provider: ^6.0.5
  http: ^1.1.0
  
  # NEW: Add these
  agora_rtc_engine: ^6.2.6
  permission_handler: ^11.0.1
\`\`\`

Run:
\`\`\`bash
cd frontend
flutter pub get
\`\`\`

### Step 2: Configure Permissions

**Android** - Update `android/app/src/main/AndroidManifest.xml`:

\`\`\`xml
<manifest>
    <!-- Add these permissions -->
    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-permission android:name="android.permission.RECORD_AUDIO"/>
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS"/>
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
    
    <application>
        ...
    </application>
</manifest>
\`\`\`

**iOS** - Update `ios/Runner/Info.plist`:

\`\`\`xml
<dict>
    <!-- Add these -->
    <key>NSMicrophoneUsageDescription</key>
    <string>KURO needs microphone access for voice reminders</string>
    
    <key>NSCameraUsageDescription</key>
    <string>KURO needs camera access for prescription scanning</string>
</dict>
\`\`\`

---

## 🚀 Step-by-Step Implementation

### Step 1: Create Agora Service (45 min)

Create `frontend/lib/services/agora_service.dart`:

\`\`\`dart
import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:agora_rtc_engine/agora_rtc_engine.dart';
import 'package:permission_handler/permission_handler.dart';

class AgoraService {
  final String baseUrl;
  RtcEngine? _engine;
  
  AgoraService({this.baseUrl = 'http://localhost:8000/api/v1'});
  
  /// Get RTC token from backend
  Future<Map<String, dynamic>> getToken({
    required String userId,
    required String channelName,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/conversational-ai/token'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'user_id': userId,
          'channel_name': channelName,
        }),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to get token: ${response.statusCode}');
      }
    } catch (e) {
      print('Error getting token: $e');
      rethrow;
    }
  }
  
  /// Start Agora agent
  Future<Map<String, dynamic>> startAgent({
    required String userId,
    required String channelName,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/conversational-ai/agent/start'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'user_id': userId,
          'channel_name': channelName,
        }),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to start agent');
      }
    } catch (e) {
      print('Error starting agent: $e');
      rethrow;
    }
  }
  
  /// Stop Agora agent
  Future<Map<String, dynamic>> stopAgent({
    required String userId,
    required String channelName,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/conversational-ai/agent/stop'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'user_id': userId,
          'channel_name': channelName,
        }),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to stop agent');
      }
    } catch (e) {
      print('Error stopping agent: $e');
      rethrow;
    }
  }
  
  /// Initialize Agora engine
  Future<RtcEngine> initializeEngine(String appId) async {
    if (_engine != null) {
      return _engine!;
    }
    
    // Request microphone permission
    await Permission.microphone.request();
    
    // Create engine
    _engine = createAgoraRtcEngine();
    await _engine!.initialize(RtcEngineContext(
      appId: appId,
      channelProfile: ChannelProfileType.channelProfileCommunication,
    ));
    
    // Enable audio
    await _engine!.enableAudio();
    
    return _engine!;
  }
  
  /// Join channel
  Future<void> joinChannel({
    required String token,
    required String channelName,
    required int uid,
  }) async {
    if (_engine == null) {
      throw Exception('Engine not initialized');
    }
    
    await _engine!.joinChannel(
      token: token,
      channelId: channelName,
      uid: uid,
      options: const ChannelMediaOptions(
        clientRoleType: ClientRoleType.clientRoleBroadcaster,
        channelProfile: ChannelProfileType.channelProfileCommunication,
      ),
    );
  }
  
  /// Leave channel
  Future<void> leaveChannel() async {
    if (_engine != null) {
      await _engine!.leaveChannel();
    }
  }
  
  /// Dispose engine
  Future<void> dispose() async {
    if (_engine != null) {
      await _engine!.leaveChannel();
      await _engine!.release();
      _engine = null;
    }
  }
  
  /// Get engine instance
  RtcEngine? get engine => _engine;
}
\`\`\`

### Step 2: Create Agora Provider (45 min)

Create `frontend/lib/providers/agora_provider.dart`:

\`\`\`dart
import 'package:flutter/foundation.dart';
import 'package:agora_rtc_engine/agora_rtc_engine.dart';
import '../services/agora_service.dart';

enum ConnectionState {
  disconnected,
  connecting,
  connected,
  failed,
}

class AgoraProvider with ChangeNotifier {
  final AgoraService _service = AgoraService();
  
  ConnectionState _connectionState = ConnectionState.disconnected;
  bool _isMuted = false;
  bool _isSpeaking = false;
  String? _error;
  List<String> _transcript = [];
  
  ConnectionState get connectionState => _connectionState;
  bool get isMuted => _isMuted;
  bool get isSpeaking => _isSpeaking;
  String? get error => _error;
  List<String> get transcript => _transcript;
  
  /// Connect to Agora
  Future<void> connect({
    required String userId,
    required String channelName,
    required String appId,
  }) async {
    _connectionState = ConnectionState.connecting;
    _error = null;
    notifyListeners();
    
    try {
      // Get token from backend
      final tokenResponse = await _service.getToken(
        userId: userId,
        channelName: channelName,
      );
      
      if (!tokenResponse['success']) {
        throw Exception('Failed to get token');
      }
      
      final token = tokenResponse['token'];
      final uid = tokenResponse['uid'];
      
      // Initialize engine
      final engine = await _service.initializeEngine(appId);
      
      // Set up event handlers
      engine.registerEventHandler(
        RtcEngineEventHandler(
          onJoinChannelSuccess: (RtcConnection connection, int elapsed) {
            _connectionState = ConnectionState.connected;
            _addTranscript('Connected to voice assistant');
            notifyListeners();
          },
          onUserJoined: (RtcConnection connection, int remoteUid, int elapsed) {
            _addTranscript('Assistant joined the call');
            notifyListeners();
          },
          onUserOffline: (RtcConnection connection, int remoteUid, UserOfflineReasonType reason) {
            _addTranscript('Assistant left the call');
            notifyListeners();
          },
          onLeaveChannel: (RtcConnection connection, RtcStats stats) {
            _connectionState = ConnectionState.disconnected;
            notifyListeners();
          },
          onError: (ErrorCodeType err, String msg) {
            _error = 'Connection error: $msg';
            _connectionState = ConnectionState.failed;
            notifyListeners();
          },
          onAudioVolumeIndication: (RtcConnection connection, List<AudioVolumeInfo> speakers, int speakerNumber, int totalVolume) {
            // Detect if user is speaking
            _isSpeaking = totalVolume > 10;
            notifyListeners();
          },
        ),
      );
      
      // Join channel
      await _service.joinChannel(
        token: token,
        channelName: channelName,
        uid: uid,
      );
      
      // Start agent
      await _service.startAgent(
        userId: userId,
        channelName: channelName,
      );
      
    } catch (e) {
      _error = 'Failed to connect: $e';
      _connectionState = ConnectionState.failed;
      notifyListeners();
    }
  }
  
  /// Disconnect from Agora
  Future<void> disconnect({
    required String userId,
    required String channelName,
  }) async {
    try {
      // Stop agent
      await _service.stopAgent(
        userId: userId,
        channelName: channelName,
      );
      
      // Leave channel
      await _service.leaveChannel();
      
      _connectionState = ConnectionState.disconnected;
      _addTranscript('Disconnected from voice assistant');
      notifyListeners();
      
    } catch (e) {
      _error = 'Failed to disconnect: $e';
      notifyListeners();
    }
  }
  
  /// Toggle mute
  Future<void> toggleMute() async {
    final engine = _service.engine;
    if (engine != null) {
      _isMuted = !_isMuted;
      await engine.muteLocalAudioStream(_isMuted);
      _addTranscript(_isMuted ? 'Microphone muted' : 'Microphone unmuted');
      notifyListeners();
    }
  }
  
  /// Add transcript message
  void _addTranscript(String message) {
    _transcript.add('${DateTime.now().toString().substring(11, 19)}: $message');
    
    // Keep only last 50 messages
    if (_transcript.length > 50) {
      _transcript.removeAt(0);
    }
  }
  
  /// Add user message (from webhook or manual)
  void addUserMessage(String message) {
    _addTranscript('You: $message');
    notifyListeners();
  }
  
  /// Add assistant message (from webhook)
  void addAssistantMessage(String message) {
    _addTranscript('Assistant: $message');
    notifyListeners();
  }
  
  /// Clear transcript
  void clearTranscript() {
    _transcript.clear();
    notifyListeners();
  }
  
  @override
  void dispose() {
    _service.dispose();
    super.dispose();
  }
}
\`\`\`

### Step 3: Create Agora Voice Screen (60-90 min)

Create `frontend/lib/screens/agora_voice/agora_voice_screen.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../../providers/agora_provider.dart';
import '../../core/theme/elderly_friendly_theme.dart';

class AgoraVoiceScreen extends StatefulWidget {
  final String userId;
  final String channelName;
  final String appId;
  
  const AgoraVoiceScreen({
    Key? key,
    required this.userId,
    required this.channelName,
    required this.appId,
  }) : super(key: key);
  
  @override
  State<AgoraVoiceScreen> createState() => _AgoraVoiceScreenState();
}

class _AgoraVoiceScreenState extends State<AgoraVoiceScreen> {
  @override
  void initState() {
    super.initState();
    // Auto-connect on screen load
    WidgetsBinding.instance.addPostFrameCallback((_) {
      _connect();
    });
  }
  
  Future<void> _connect() async {
    await context.read<AgoraProvider>().connect(
      userId: widget.userId,
      channelName: widget.channelName,
      appId: widget.appId,
    );
  }
  
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Voice Assistant'),
        backgroundColor: ElderlyFriendlyTheme.primaryColor,
        actions: [
          Consumer<AgoraProvider>(
            builder: (context, provider, child) {
              return Padding(
                padding: const EdgeInsets.all(8.0),
                child: _buildConnectionIndicator(provider.connectionState),
              );
            },
          ),
        ],
      ),
      body: Consumer<AgoraProvider>(
        builder: (context, provider, child) {
          return Column(
            children: [
              // Connection Status Banner
              if (provider.connectionState == ConnectionState.connecting)
                _buildStatusBanner(
                  'Connecting...',
                  Colors.orange,
                  Icons.sync,
                ),
              
              if (provider.connectionState == ConnectionState.failed)
                _buildStatusBanner(
                  provider.error ?? 'Connection failed',
                  Colors.red,
                  Icons.error,
                ),
              
              // Transcript
              Expanded(
                child: _buildTranscript(provider.transcript),
              ),
              
              // Speaking Indicator
              if (provider.isSpeaking)
                Container(
                  padding: const EdgeInsets.all(16),
                  color: Colors.green.shade50,
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Icon(
                        Icons.mic,
                        color: Colors.green,
                        size: 24,
                      ),
                      const SizedBox(width: 12),
                      const Text(
                        'Listening...',
                        style: TextStyle(
                          fontSize: 20,
                          fontWeight: FontWeight.bold,
                          color: Colors.green,
                        ),
                      ),
                    ],
                  ),
                ),
              
              // Controls
              _buildControls(provider),
            ],
          );
        },
      ),
    );
  }
  
  Widget _buildConnectionIndicator(ConnectionState state) {
    Color color;
    IconData icon;
    
    switch (state) {
      case ConnectionState.connected:
        color = Colors.green;
        icon = Icons.check_circle;
        break;
      case ConnectionState.connecting:
        color = Colors.orange;
        icon = Icons.sync;
        break;
      case ConnectionState.failed:
        color = Colors.red;
        icon = Icons.error;
        break;
      default:
        color = Colors.grey;
        icon = Icons.circle;
    }
    
    return Row(
      children: [
        Icon(icon, color: color, size: 20),
        const SizedBox(width: 8),
        Text(
          state.toString().split('.').last.toUpperCase(),
          style: TextStyle(
            color: color,
            fontSize: 14,
            fontWeight: FontWeight.bold,
          ),
        ),
      ],
    );
  }
  
  Widget _buildStatusBanner(String message, Color color, IconData icon) {
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(16),
      color: color.withOpacity(0.1),
      child: Row(
        children: [
          Icon(icon, color: color, size: 24),
          const SizedBox(width: 12),
          Expanded(
            child: Text(
              message,
              style: TextStyle(
                fontSize: 18,
                color: color,
                fontWeight: FontWeight.w500,
              ),
            ),
          ),
        ],
      ),
    );
  }
  
  Widget _buildTranscript(List<String> messages) {
    if (messages.isEmpty) {
      return Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(
              Icons.mic_none,
              size: 100,
              color: Colors.grey.shade300,
            ),
            const SizedBox(height: 24),
            Text(
              'Start speaking to your\nvoice assistant',
              style: TextStyle(
                fontSize: 22,
                color: Colors.grey.shade600,
                height: 1.5,
              ),
              textAlign: TextAlign.center,
            ),
          ],
        ),
      );
    }
    
    return ListView.builder(
      padding: const EdgeInsets.all(16),
      itemCount: messages.length,
      itemBuilder: (context, index) {
        final message = messages[index];
        final isUser = message.contains('You:');
        final isAssistant = message.contains('Assistant:');
        
        return Container(
          margin: const EdgeInsets.only(bottom: 12),
          padding: const EdgeInsets.all(16),
          decoration: BoxDecoration(
            color: isUser
                ? ElderlyFriendlyTheme.primaryColor.withOpacity(0.1)
                : isAssistant
                    ? Colors.green.shade50
                    : Colors.grey.shade50,
            borderRadius: BorderRadius.circular(12),
            border: Border.all(
              color: isUser
                  ? ElderlyFriendlyTheme.primaryColor
                  : isAssistant
                      ? Colors.green
                      : Colors.grey.shade300,
              width: 2,
            ),
          ),
          child: Text(
            message,
            style: const TextStyle(
              fontSize: 18,
              height: 1.5,
            ),
          ),
        );
      },
    );
  }
  
  Widget _buildControls(AgoraProvider provider) {
    return Container(
      padding: const EdgeInsets.all(24),
      decoration: BoxDecoration(
        color: Colors.white,
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.1),
            blurRadius: 10,
            offset: const Offset(0, -5),
          ),
        ],
      ),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceEvenly,
        children: [
          // Mute Button
          _buildControlButton(
            icon: provider.isMuted ? Icons.mic_off : Icons.mic,
            label: provider.isMuted ? 'Unmute' : 'Mute',
            color: provider.isMuted ? Colors.red : ElderlyFriendlyTheme.primaryColor,
            onPressed: provider.connectionState == ConnectionState.connected
                ? () => provider.toggleMute()
                : null,
          ),
          
          // End Call Button
          _buildControlButton(
            icon: Icons.call_end,
            label: 'End Call',
            color: Colors.red,
            onPressed: provider.connectionState != ConnectionState.disconnected
                ? () => _disconnect()
                : null,
          ),
        ],
      ),
    );
  }
  
  Widget _buildControlButton({
    required IconData icon,
    required String label,
    required Color color,
    required VoidCallback? onPressed,
  }) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        ElevatedButton(
          onPressed: onPressed,
          style: ElevatedButton.styleFrom(
            backgroundColor: color,
            shape: const CircleBorder(),
            padding: const EdgeInsets.all(24),
            elevation: 4,
          ),
          child: Icon(
            icon,
            size: 40,
            color: Colors.white,
          ),
        ),
        const SizedBox(height: 8),
        Text(
          label,
          style: TextStyle(
            fontSize: 18,
            fontWeight: FontWeight.w500,
            color: color,
          ),
        ),
      ],
    );
  }
  
  Future<void> _disconnect() async {
    await context.read<AgoraProvider>().disconnect(
      userId: widget.userId,
      channelName: widget.channelName,
    );
    
    if (mounted) {
      Navigator.pop(context);
    }
  }
  
  @override
  void dispose() {
    // Disconnect when leaving screen
    context.read<AgoraProvider>().disconnect(
      userId: widget.userId,
      channelName: widget.channelName,
    );
    super.dispose();
  }
}
\`\`\`

**Continue in next message...**
