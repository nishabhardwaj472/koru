# 🔒 Flutter Consent Screen Implementation

**Time**: 2-3 hours  
**Difficulty**: Easy  
**Backend API**: ✅ Ready

---

## 📋 What You're Building

A privacy consent screen that:
- Displays clear consent information
- Has toggle switches for each consent type
- Shows privacy policy
- Saves consent to backend
- Follows elderly-friendly design

---

## 🎯 Step-by-Step Implementation

### Step 1: Create Consent Service (30 min)

Create `frontend/lib/services/consent_service.dart`:

\`\`\`dart
import 'dart:convert';
import 'package:http/http.dart' as http;

class ConsentService {
  final String baseUrl;
  
  ConsentService({this.baseUrl = 'http://localhost:8000/api/v1'});
  
  /// Grant consent for a specific type
  Future<Map<String, dynamic>> grantConsent({
    required String userId,
    required String consentType,
    Map<String, dynamic>? metadata,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/consent/grant'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'user_id': userId,
          'consent_type': consentType,
          'metadata': metadata ?? {},
        }),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to grant consent: ${response.statusCode}');
      }
    } catch (e) {
      print('Error granting consent: $e');
      rethrow;
    }
  }
  
  /// Revoke consent
  Future<Map<String, dynamic>> revokeConsent({
    required String userId,
    required String consentType,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/consent/revoke'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'user_id': userId,
          'consent_type': consentType,
        }),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to revoke consent');
      }
    } catch (e) {
      print('Error revoking consent: $e');
      rethrow;
    }
  }
  
  /// Get all consents for user
  Future<Map<String, dynamic>> getConsentStatus(String userId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/consent/status/$userId'),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to get consent status');
      }
    } catch (e) {
      print('Error getting consent status: $e');
      rethrow;
    }
  }
  
  /// Check specific consent
  Future<bool> checkConsent({
    required String userId,
    required String consentType,
  }) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/consent/check/$userId/$consentType'),
      );
      
      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        return data['granted'] ?? false;
      }
      return false;
    } catch (e) {
      print('Error checking consent: $e');
      return false;
    }
  }
  
  /// Bulk grant consents (useful for onboarding)
  Future<Map<String, dynamic>> bulkGrantConsents({
    required String userId,
    required List<String> consentTypes,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/consent/bulk-grant'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'user_id': userId,
          'consent_types': consentTypes,
        }),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to bulk grant consents');
      }
    } catch (e) {
      print('Error bulk granting consents: $e');
      rethrow;
    }
  }
}
\`\`\`

### Step 2: Create Consent Provider (30 min)

Create `frontend/lib/providers/consent_provider.dart`:

\`\`\`dart
import 'package:flutter/foundation.dart';
import '../services/consent_service.dart';

class ConsentProvider with ChangeNotifier {
  final ConsentService _consentService = ConsentService();
  
  Map<String, bool> _consents = {
    'voice_processing': false,
    'audio_recording': false,
    'data_sharing': false,
    'family_notifications': false,
  };
  
  bool _isLoading = false;
  String? _error;
  
  Map<String, bool> get consents => _consents;
  bool get isLoading => _isLoading;
  String? get error => _error;
  
  /// Load consent status from backend
  Future<void> loadConsents(String userId) async {
    _isLoading = true;
    _error = null;
    notifyListeners();
    
    try {
      final result = await _consentService.getConsentStatus(userId);
      
      if (result['success']) {
        final consentData = result['consents'] as Map<String, dynamic>;
        
        // Update local state
        consentData.forEach((key, value) {
          if (value is Map && value.containsKey('granted')) {
            _consents[key] = value['granted'] as bool;
          }
        });
      }
    } catch (e) {
      _error = 'Failed to load consents: $e';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }
  
  /// Toggle consent
  Future<void> toggleConsent(String userId, String consentType) async {
    final currentValue = _consents[consentType] ?? false;
    
    try {
      if (currentValue) {
        // Revoke
        await _consentService.revokeConsent(
          userId: userId,
          consentType: consentType,
        );
        _consents[consentType] = false;
      } else {
        // Grant
        await _consentService.grantConsent(
          userId: userId,
          consentType: consentType,
        );
        _consents[consentType] = true;
      }
      
      notifyListeners();
    } catch (e) {
      _error = 'Failed to update consent: $e';
      notifyListeners();
    }
  }
  
  /// Save all consents
  Future<bool> saveAllConsents(String userId) async {
    _isLoading = true;
    _error = null;
    notifyListeners();
    
    try {
      // Get list of granted consents
      final grantedConsents = _consents.entries
          .where((entry) => entry.value)
          .map((entry) => entry.key)
          .toList();
      
      if (grantedConsents.isNotEmpty) {
        await _consentService.bulkGrantConsents(
          userId: userId,
          consentTypes: grantedConsents,
        );
      }
      
      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _error = 'Failed to save consents: $e';
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }
}
\`\`\`

### Step 3: Create Consent Screen UI (60-90 min)

Create `frontend/lib/screens/consent/consent_screen.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../../providers/consent_provider.dart';
import '../../core/theme/elderly_friendly_theme.dart';

class ConsentScreen extends StatefulWidget {
  final String userId;
  final VoidCallback? onComplete;
  
  const ConsentScreen({
    Key? key,
    required this.userId,
    this.onComplete,
  }) : super(key: key);
  
  @override
  State<ConsentScreen> createState() => _ConsentScreenState();
}

class _ConsentScreenState extends State<ConsentScreen> {
  @override
  void initState() {
    super.initState();
    // Load existing consents
    WidgetsBinding.instance.addPostFrameCallback((_) {
      context.read<ConsentProvider>().loadConsents(widget.userId);
    });
  }
  
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Privacy & Consent'),
        backgroundColor: ElderlyFriendlyTheme.primaryColor,
      ),
      body: Consumer<ConsentProvider>(
        builder: (context, provider, child) {
          if (provider.isLoading) {
            return const Center(
              child: CircularProgressIndicator(),
            );
          }
          
          return SingleChildScrollView(
            padding: const EdgeInsets.all(24.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                // Header
                const Text(
                  'Your Privacy Matters',
                  style: TextStyle(
                    fontSize: 32,
                    fontWeight: FontWeight.bold,
                    color: ElderlyFriendlyTheme.primaryColor,
                  ),
                ),
                const SizedBox(height: 16),
                const Text(
                  'We need your permission to provide the best experience. You can change these settings anytime.',
                  style: TextStyle(
                    fontSize: 20,
                    height: 1.5,
                  ),
                ),
                const SizedBox(height: 32),
                
                // Consent Items
                _buildConsentItem(
                  context,
                  provider,
                  'voice_processing',
                  '🎤 Voice Processing',
                  'Allow us to process your voice commands to help you manage medications',
                  isRequired: true,
                ),
                const SizedBox(height: 20),
                
                _buildConsentItem(
                  context,
                  provider,
                  'audio_recording',
                  '🔊 Audio Recording',
                  'Optionally record audio for quality improvement (recordings are deleted after 30 days)',
                  isRequired: false,
                ),
                const SizedBox(height: 20),
                
                _buildConsentItem(
                  context,
                  provider,
                  'data_sharing',
                  '📊 Anonymous Data Sharing',
                  'Share anonymous usage data to help improve the app for everyone',
                  isRequired: false,
                ),
                const SizedBox(height: 20),
                
                _buildConsentItem(
                  context,
                  provider,
                  'family_notifications',
                  '👨‍👩‍👧 Family Notifications',
                  'Allow us to notify your family members if you miss medications',
                  isRequired: false,
                ),
                
                const SizedBox(height: 32),
                
                // Privacy Policy Link
                TextButton(
                  onPressed: () => _showPrivacyPolicy(context),
                  child: const Text(
                    '📄 Read Full Privacy Policy',
                    style: TextStyle(
                      fontSize: 18,
                      decoration: TextDecoration.underline,
                    ),
                  ),
                ),
                
                const SizedBox(height: 32),
                
                // Error Message
                if (provider.error != null)
                  Container(
                    padding: const EdgeInsets.all(16),
                    decoration: BoxDecoration(
                      color: Colors.red.shade50,
                      borderRadius: BorderRadius.circular(12),
                    ),
                    child: Text(
                      provider.error!,
                      style: const TextStyle(
                        color: Colors.red,
                        fontSize: 16,
                      ),
                    ),
                  ),
                
                const SizedBox(height: 24),
                
                // Action Buttons
                Row(
                  children: [
                    Expanded(
                      child: ElevatedButton(
                        onPressed: provider.isLoading
                            ? null
                            : () => _handleSave(context, provider),
                        style: ElevatedButton.styleFrom(
                          backgroundColor: ElderlyFriendlyTheme.primaryColor,
                          padding: const EdgeInsets.symmetric(vertical: 20),
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(12),
                          ),
                        ),
                        child: const Text(
                          'Save & Continue',
                          style: TextStyle(
                            fontSize: 22,
                            fontWeight: FontWeight.bold,
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
                
                const SizedBox(height: 16),
                
                // Skip Button (if optional)
                if (widget.onComplete != null)
                  Center(
                    child: TextButton(
                      onPressed: widget.onComplete,
                      child: const Text(
                        'Skip for Now',
                        style: TextStyle(
                          fontSize: 18,
                          color: Colors.grey,
                        ),
                      ),
                    ),
                  ),
              ],
            ),
          );
        },
      ),
    );
  }
  
  Widget _buildConsentItem(
    BuildContext context,
    ConsentProvider provider,
    String consentType,
    String title,
    String description,
    {bool isRequired = false}
  ) {
    final isGranted = provider.consents[consentType] ?? false;
    
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: Colors.grey.shade50,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(
          color: isGranted ? Colors.green : Colors.grey.shade300,
          width: 2,
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Expanded(
                child: Text(
                  title,
                  style: const TextStyle(
                    fontSize: 22,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ),
              if (isRequired)
                Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 12,
                    vertical: 6,
                  ),
                  decoration: BoxDecoration(
                    color: Colors.orange,
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: const Text(
                    'Required',
                    style: TextStyle(
                      color: Colors.white,
                      fontSize: 14,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
            ],
          ),
          const SizedBox(height: 12),
          Text(
            description,
            style: const TextStyle(
              fontSize: 18,
              height: 1.5,
              color: Colors.black87,
            ),
          ),
          const SizedBox(height: 16),
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Text(
                isGranted ? 'Enabled' : 'Disabled',
                style: TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                  color: isGranted ? Colors.green : Colors.grey,
                ),
              ),
              Switch(
                value: isGranted,
                onChanged: (value) {
                  provider.toggleConsent(widget.userId, consentType);
                },
                activeColor: Colors.green,
              ),
            ],
          ),
        ],
      ),
    );
  }
  
  void _showPrivacyPolicy(BuildContext context) {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Privacy Policy'),
        content: const SingleChildScrollView(
          child: Text(
            'KURO Privacy Policy\n\n'
            '1. Data Collection: We collect only necessary data to provide medication reminders.\n\n'
            '2. Voice Processing: Voice commands are processed securely and not stored permanently.\n\n'
            '3. Audio Recording: Optional audio recordings are encrypted and deleted after 30 days.\n\n'
            '4. Data Sharing: We never sell your personal data. Anonymous usage data helps improve the app.\n\n'
            '5. Family Notifications: Your family members receive alerts only if you consent.\n\n'
            '6. Your Rights: You can revoke consent anytime in Settings.\n\n'
            '7. Security: All data is encrypted and stored securely.\n\n'
            'For full policy, visit: www.kuro.app/privacy',
            style: TextStyle(fontSize: 16, height: 1.5),
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text(
              'Close',
              style: TextStyle(fontSize: 18),
            ),
          ),
        ],
      ),
    );
  }
  
  Future<void> _handleSave(
    BuildContext context,
    ConsentProvider provider,
  ) async {
    // Check if required consents are granted
    if (!provider.consents['voice_processing']!) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text(
            'Voice processing is required to use KURO',
            style: TextStyle(fontSize: 18),
          ),
          backgroundColor: Colors.orange,
        ),
      );
      return;
    }
    
    // Save consents
    final success = await provider.saveAllConsents(widget.userId);
    
    if (success) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text(
            '✅ Consent preferences saved!',
            style: TextStyle(fontSize: 18),
          ),
          backgroundColor: Colors.green,
        ),
      );
      
      // Call completion callback
      if (widget.onComplete != null) {
        widget.onComplete!();
      } else {
        Navigator.pop(context);
      }
    }
  }
}
\`\`\`

### Step 4: Register Provider (10 min)

Update `frontend/lib/main.dart`:

\`\`\`dart
import 'package:provider/provider.dart';
import 'providers/consent_provider.dart';

void main() {
  runApp(
    MultiProvider(
      providers: [
        // Existing providers...
        ChangeNotifierProvider(create: (_) => ConsentProvider()),
      ],
      child: MyApp(),
    ),
  );
}
\`\`\`

### Step 5: Add Navigation (10 min)

Add to your settings screen or onboarding flow:

\`\`\`dart
Navigator.push(
  context,
  MaterialPageRoute(
    builder: (context) => ConsentScreen(
      userId: 'user_123',
      onComplete: () {
        // Navigate to next screen
        Navigator.pop(context);
      },
    ),
  ),
);
\`\`\`

---

## 🧪 Testing

Test these scenarios:

1. **Load Screen**
   \`\`\`dart
   // Should load existing consents from backend
   \`\`\`

2. **Toggle Consent**
   \`\`\`dart
   // Tap switch, should update backend
   \`\`\`

3. **Save Consents**
   \`\`\`dart
   // Tap "Save & Continue", should save to backend
   \`\`\`

4. **View Privacy Policy**
   \`\`\`dart
   // Tap "Read Full Privacy Policy", should show dialog
   \`\`\`

5. **Required Consent**
   \`\`\`dart
   // Try to save without voice_processing, should show error
   \`\`\`

---

## ✅ Completion Checklist

- [ ] ConsentService created
- [ ] ConsentProvider created
- [ ] ConsentScreen UI created
- [ ] Provider registered in main.dart
- [ ] Navigation added
- [ ] Tested loading consents
- [ ] Tested toggling consents
- [ ] Tested saving consents
- [ ] Tested privacy policy dialog
- [ ] Tested required consent validation
- [ ] Tested on real device
- [ ] Large buttons (60x60 dp)
- [ ] High contrast text
- [ ] Clear labels

---

## 🎉 Done!

Your consent screen is complete! Move on to the next component: **Onboarding Flow**.

See `FLUTTER_ONBOARDING_FLOW.md` for the next implementation.
