# 🚀 Flutter Onboarding Flow Implementation

**Time**: 3-4 hours  
**Difficulty**: Medium  
**Backend API**: ✅ Ready

---

## 📋 What You're Building

An 8-step onboarding wizard that:
- Welcomes new users
- Collects language preference
- Gets consent
- Sets up profile
- Adds family contacts (optional)
- Shows quick tutorial
- Celebrates completion
- Tracks progress with backend

---

## 🎯 Onboarding Steps

1. **Welcome** - Introduce KURO
2. **Language Selection** - Choose preferred language
3. **Consent** - Privacy settings (reuse ConsentScreen)
4. **Profile Setup** - Name, age, phone
5. **Family Contacts** - Add emergency contacts (optional)
6. **Tutorial** - Quick tips
7. **Completion** - Celebration screen

---

## 🚀 Step-by-Step Implementation

### Step 1: Create Onboarding Service (30 min)

Create `frontend/lib/services/onboarding_service.dart`:

\`\`\`dart
import 'dart:convert';
import 'package:http/http.dart' as http;

class OnboardingService {
  final String baseUrl;
  
  OnboardingService({this.baseUrl = 'http://localhost:8000/api/v1'});
  
  /// Start onboarding for a user
  Future<Map<String, dynamic>> startOnboarding(String userId) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/onboarding/start/$userId'),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to start onboarding');
      }
    } catch (e) {
      print('Error starting onboarding: $e');
      rethrow;
    }
  }
  
  /// Complete a step
  Future<Map<String, dynamic>> completeStep({
    required String userId,
    required String step,
    Map<String, dynamic>? data,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/onboarding/complete-step'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'user_id': userId,
          'step': step,
          'data': data ?? {},
        }),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to complete step');
      }
    } catch (e) {
      print('Error completing step: $e');
      rethrow;
    }
  }
  
  /// Skip a step
  Future<Map<String, dynamic>> skipStep({
    required String userId,
    required String step,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/onboarding/skip-step'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'user_id': userId,
          'step': step,
        }),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to skip step');
      }
    } catch (e) {
      print('Error skipping step: $e');
      rethrow;
    }
  }
  
  /// Get onboarding progress
  Future<Map<String, dynamic>> getProgress(String userId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/onboarding/progress/$userId'),
      );
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to get progress');
      }
    } catch (e) {
      print('Error getting progress: $e');
      rethrow;
    }
  }
}
\`\`\`

### Step 2: Create Onboarding Provider (30 min)

Create `frontend/lib/providers/onboarding_provider.dart`:

\`\`\`dart
import 'package:flutter/foundation.dart';
import '../services/onboarding_service.dart';

class OnboardingProvider with ChangeNotifier {
  final OnboardingService _service = OnboardingService();
  
  int _currentStep = 0;
  double _progress = 0.0;
  bool _isLoading = false;
  String? _error;
  
  // User data collected during onboarding
  Map<String, dynamic> _userData = {};
  
  int get currentStep => _currentStep;
  double get progress => _progress;
  bool get isLoading => _isLoading;
  String? get error => _error;
  Map<String, dynamic> get userData => _userData;
  
  final List<String> _steps = [
    'welcome',
    'language_selection',
    'consent',
    'profile_setup',
    'family_contacts',
    'tutorial',
    'completion',
  ];
  
  int get totalSteps => _steps.length;
  String get currentStepName => _steps[_currentStep];
  
  /// Start onboarding
  Future<void> startOnboarding(String userId) async {
    _isLoading = true;
    _error = null;
    notifyListeners();
    
    try {
      await _service.startOnboarding(userId);
      _currentStep = 0;
      _progress = 0.0;
    } catch (e) {
      _error = 'Failed to start onboarding: $e';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }
  
  /// Move to next step
  Future<void> nextStep(String userId, {Map<String, dynamic>? data}) async {
    if (_currentStep >= _steps.length - 1) return;
    
    _isLoading = true;
    _error = null;
    notifyListeners();
    
    try {
      // Save data for current step
      if (data != null) {
        _userData.addAll(data);
      }
      
      // Complete current step in backend
      await _service.completeStep(
        userId: userId,
        step: _steps[_currentStep],
        data: data,
      );
      
      // Move to next step
      _currentStep++;
      _progress = _currentStep / _steps.length;
    } catch (e) {
      _error = 'Failed to proceed: $e';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }
  
  /// Skip current step
  Future<void> skipStep(String userId) async {
    if (_currentStep >= _steps.length - 1) return;
    
    _isLoading = true;
    _error = null;
    notifyListeners();
    
    try {
      await _service.skipStep(
        userId: userId,
        step: _steps[_currentStep],
      );
      
      _currentStep++;
      _progress = _currentStep / _steps.length;
    } catch (e) {
      _error = 'Failed to skip step: $e';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }
  
  /// Go to previous step
  void previousStep() {
    if (_currentStep > 0) {
      _currentStep--;
      _progress = _currentStep / _steps.length;
      notifyListeners();
    }
  }
  
  /// Reset onboarding
  void reset() {
    _currentStep = 0;
    _progress = 0.0;
    _userData.clear();
    _error = null;
    notifyListeners();
  }
}
\`\`\`

### Step 3: Create Main Onboarding Flow (45 min)

Create `frontend/lib/screens/onboarding/onboarding_flow.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../../providers/onboarding_provider.dart';
import '../../core/theme/elderly_friendly_theme.dart';
import 'welcome_step.dart';
import 'language_step.dart';
import 'consent_step.dart';
import 'profile_step.dart';
import 'family_contacts_step.dart';
import 'tutorial_step.dart';
import 'completion_step.dart';

class OnboardingFlow extends StatefulWidget {
  final String userId;
  final VoidCallback onComplete;
  
  const OnboardingFlow({
    Key? key,
    required this.userId,
    required this.onComplete,
  }) : super(key: key);
  
  @override
  State<OnboardingFlow> createState() => _OnboardingFlowState();
}

class _OnboardingFlowState extends State<OnboardingFlow> {
  late PageController _pageController;
  
  @override
  void initState() {
    super.initState();
    _pageController = PageController();
    
    // Start onboarding
    WidgetsBinding.instance.addPostFrameCallback((_) {
      context.read<OnboardingProvider>().startOnboarding(widget.userId);
    });
  }
  
  @override
  void dispose() {
    _pageController.dispose();
    super.dispose();
  }
  
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Consumer<OnboardingProvider>(
          builder: (context, provider, child) {
            return Column(
              children: [
                // Progress Bar
                _buildProgressBar(provider),
                
                // Content
                Expanded(
                  child: PageView(
                    controller: _pageController,
                    physics: const NeverScrollableScrollPhysics(),
                    children: [
                      WelcomeStep(
                        onNext: () => _handleNext(provider),
                      ),
                      LanguageStep(
                        onNext: (language) => _handleNext(provider, data: {'language': language}),
                        onBack: () => _handleBack(provider),
                      ),
                      ConsentStep(
                        userId: widget.userId,
                        onNext: () => _handleNext(provider),
                        onBack: () => _handleBack(provider),
                      ),
                      ProfileStep(
                        onNext: (profileData) => _handleNext(provider, data: profileData),
                        onBack: () => _handleBack(provider),
                      ),
                      FamilyContactsStep(
                        userId: widget.userId,
                        onNext: () => _handleNext(provider),
                        onSkip: () => _handleSkip(provider),
                        onBack: () => _handleBack(provider),
                      ),
                      TutorialStep(
                        onNext: () => _handleNext(provider),
                        onBack: () => _handleBack(provider),
                      ),
                      CompletionStep(
                        onComplete: widget.onComplete,
                      ),
                    ],
                  ),
                ),
              ],
            );
          },
        ),
      ),
    );
  }
  
  Widget _buildProgressBar(OnboardingProvider provider) {
    return Container(
      padding: const EdgeInsets.all(16),
      child: Column(
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Text(
                'Step ${provider.currentStep + 1} of ${provider.totalSteps}',
                style: const TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                ),
              ),
              Text(
                '${(provider.progress * 100).toInt()}%',
                style: const TextStyle(
                  fontSize: 18,
                  color: ElderlyFriendlyTheme.primaryColor,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ],
          ),
          const SizedBox(height: 8),
          LinearProgressIndicator(
            value: provider.progress,
            backgroundColor: Colors.grey.shade200,
            valueColor: const AlwaysStoppedAnimation<Color>(
              ElderlyFriendlyTheme.primaryColor,
            ),
            minHeight: 8,
          ),
        ],
      ),
    );
  }
  
  Future<void> _handleNext(OnboardingProvider provider, {Map<String, dynamic>? data}) async {
    await provider.nextStep(widget.userId, data: data);
    
    if (provider.error == null) {
      _pageController.nextPage(
        duration: const Duration(milliseconds: 300),
        curve: Curves.easeInOut,
      );
    } else {
      _showError(provider.error!);
    }
  }
  
  void _handleBack(OnboardingProvider provider) {
    provider.previousStep();
    _pageController.previousPage(
      duration: const Duration(milliseconds: 300),
      curve: Curves.easeInOut,
    );
  }
  
  Future<void> _handleSkip(OnboardingProvider provider) async {
    await provider.skipStep(widget.userId);
    
    if (provider.error == null) {
      _pageController.nextPage(
        duration: const Duration(milliseconds: 300),
        curve: Curves.easeInOut,
      );
    }
  }
  
  void _showError(String error) {
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text(
          error,
          style: const TextStyle(fontSize: 18),
        ),
        backgroundColor: Colors.red,
      ),
    );
  }
}
\`\`\`

### Step 4: Create Individual Step Screens (90 min)

#### 4.1 Welcome Step

Create `frontend/lib/screens/onboarding/welcome_step.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import '../../core/theme/elderly_friendly_theme.dart';

class WelcomeStep extends StatelessWidget {
  final VoidCallback onNext;
  
  const WelcomeStep({
    Key? key,
    required this.onNext,
  }) : super(key: key);
  
  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(24.0),
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          // Logo
          Container(
            width: 150,
            height: 150,
            decoration: BoxDecoration(
              color: ElderlyFriendlyTheme.primaryColor,
              shape: BoxShape.circle,
            ),
            child: const Icon(
              Icons.medical_services,
              size: 80,
              color: Colors.white,
            ),
          ),
          
          const SizedBox(height: 40),
          
          // Title
          const Text(
            'Welcome to KURO!',
            style: TextStyle(
              fontSize: 36,
              fontWeight: FontWeight.bold,
              color: ElderlyFriendlyTheme.primaryColor,
            ),
            textAlign: TextAlign.center,
          ),
          
          const SizedBox(height: 24),
          
          // Description
          const Text(
            'Your personal medication reminder assistant',
            style: TextStyle(
              fontSize: 22,
              height: 1.5,
            ),
            textAlign: TextAlign.center,
          ),
          
          const SizedBox(height: 16),
          
          const Text(
            '• Never miss a dose\n'
            '• Voice-powered reminders\n'
            '• Family notifications\n'
            '• Easy to use',
            style: TextStyle(
              fontSize: 20,
              height: 1.8,
            ),
          ),
          
          const Spacer(),
          
          // Get Started Button
          SizedBox(
            width: double.infinity,
            child: ElevatedButton(
              onPressed: onNext,
              style: ElevatedButton.styleFrom(
                backgroundColor: ElderlyFriendlyTheme.primaryColor,
                padding: const EdgeInsets.symmetric(vertical: 20),
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(12),
                ),
              ),
              child: const Text(
                'Get Started',
                style: TextStyle(
                  fontSize: 24,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
\`\`\`

#### 4.2 Language Step

Create `frontend/lib/screens/onboarding/language_step.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import '../../core/theme/elderly_friendly_theme.dart';

class LanguageStep extends StatefulWidget {
  final Function(String) onNext;
  final VoidCallback onBack;
  
  const LanguageStep({
    Key? key,
    required this.onNext,
    required this.onBack,
  }) : super(key: key);
  
  @override
  State<LanguageStep> createState() => _LanguageStepState();
}

class _LanguageStepState extends State<LanguageStep> {
  String _selectedLanguage = 'en';
  
  final List<Map<String, String>> _languages = [
    {'code': 'en', 'name': 'English', 'native': 'English'},
    {'code': 'hi', 'name': 'Hindi', 'native': 'हिंदी'},
    {'code': 'bn', 'name': 'Bengali', 'native': 'বাংলা'},
    {'code': 'ta', 'name': 'Tamil', 'native': 'தமிழ்'},
    {'code': 'te', 'name': 'Telugu', 'native': 'తెలుగు'},
    {'code': 'mr', 'name': 'Marathi', 'native': 'मराठी'},
  ];
  
  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(24.0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          // Title
          const Text(
            'Choose Your Language',
            style: TextStyle(
              fontSize: 32,
              fontWeight: FontWeight.bold,
              color: ElderlyFriendlyTheme.primaryColor,
            ),
          ),
          
          const SizedBox(height: 16),
          
          const Text(
            'Select your preferred language for the app',
            style: TextStyle(
              fontSize: 20,
              height: 1.5,
            ),
          ),
          
          const SizedBox(height: 32),
          
          // Language List
          Expanded(
            child: ListView.builder(
              itemCount: _languages.length,
              itemBuilder: (context, index) {
                final lang = _languages[index];
                final isSelected = _selectedLanguage == lang['code'];
                
                return Container(
                  margin: const EdgeInsets.only(bottom: 16),
                  child: InkWell(
                    onTap: () {
                      setState(() {
                        _selectedLanguage = lang['code']!;
                      });
                    },
                    child: Container(
                      padding: const EdgeInsets.all(20),
                      decoration: BoxDecoration(
                        color: isSelected
                            ? ElderlyFriendlyTheme.primaryColor.withOpacity(0.1)
                            : Colors.grey.shade50,
                        borderRadius: BorderRadius.circular(16),
                        border: Border.all(
                          color: isSelected
                              ? ElderlyFriendlyTheme.primaryColor
                              : Colors.grey.shade300,
                          width: 2,
                        ),
                      ),
                      child: Row(
                        children: [
                          Radio<String>(
                            value: lang['code']!,
                            groupValue: _selectedLanguage,
                            onChanged: (value) {
                              setState(() {
                                _selectedLanguage = value!;
                              });
                            },
                          ),
                          const SizedBox(width: 16),
                          Expanded(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Text(
                                  lang['native']!,
                                  style: const TextStyle(
                                    fontSize: 24,
                                    fontWeight: FontWeight.bold,
                                  ),
                                ),
                                Text(
                                  lang['name']!,
                                  style: TextStyle(
                                    fontSize: 18,
                                    color: Colors.grey.shade600,
                                  ),
                                ),
                              ],
                            ),
                          ),
                          if (isSelected)
                            const Icon(
                              Icons.check_circle,
                              color: ElderlyFriendlyTheme.primaryColor,
                              size: 32,
                            ),
                        ],
                      ),
                    ),
                  ),
                );
              },
            ),
          ),
          
          const SizedBox(height: 24),
          
          // Navigation Buttons
          Row(
            children: [
              Expanded(
                child: OutlinedButton(
                  onPressed: widget.onBack,
                  style: OutlinedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 20),
                    side: const BorderSide(
                      color: ElderlyFriendlyTheme.primaryColor,
                      width: 2,
                    ),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                    ),
                  ),
                  child: const Text(
                    'Back',
                    style: TextStyle(
                      fontSize: 22,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 16),
              Expanded(
                flex: 2,
                child: ElevatedButton(
                  onPressed: () => widget.onNext(_selectedLanguage),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: ElderlyFriendlyTheme.primaryColor,
                    padding: const EdgeInsets.symmetric(vertical: 20),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                    ),
                  ),
                  child: const Text(
                    'Continue',
                    style: TextStyle(
                      fontSize: 22,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}
\`\`\`

**Continue in next message due to length...**
