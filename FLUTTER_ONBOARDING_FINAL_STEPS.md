# 🎉 Onboarding Flow - Final Steps

**Tutorial and Completion Steps**

---

## Step 4.6: Tutorial Step

Create `frontend/lib/screens/onboarding/tutorial_step.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import '../../core/theme/elderly_friendly_theme.dart';

class TutorialStep extends StatefulWidget {
  final VoidCallback onNext;
  final VoidCallback onBack;
  
  const TutorialStep({
    Key? key,
    required this.onNext,
    required this.onBack,
  }) : super(key: key);
  
  @override
  State<TutorialStep> createState() => _TutorialStepState();
}

class _TutorialStepState extends State<TutorialStep> {
  final PageController _pageController = PageController();
  int _currentPage = 0;
  
  final List<Map<String, dynamic>> _tips = [
    {
      'icon': Icons.camera_alt,
      'title': 'Scan Prescriptions',
      'description': 'Take a photo of your prescription and we\'ll automatically add your medications',
    },
    {
      'icon': Icons.mic,
      'title': 'Voice Commands',
      'description': 'Just speak to KURO! Say "What medications do I have?" or "Mark as taken"',
    },
    {
      'icon': Icons.notifications_active,
      'title': 'Never Miss a Dose',
      'description': 'Get voice reminders at the right time. Your family will be notified if you miss a dose',
    },
    {
      'icon': Icons.bar_chart,
      'title': 'Track Progress',
      'description': 'See your adherence rate and share reports with your doctor',
    },
  ];
  
  @override
  void dispose() {
    _pageController.dispose();
    super.dispose();
  }
  
  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(24.0),
      child: Column(
        children: [
          const Text(
            'Quick Tips',
            style: TextStyle(
              fontSize: 32,
              fontWeight: FontWeight.bold,
              color: ElderlyFriendlyTheme.primaryColor,
            ),
          ),
          
          const SizedBox(height: 32),
          
          Expanded(
            child: PageView.builder(
              controller: _pageController,
              onPageChanged: (index) {
                setState(() {
                  _currentPage = index;
                });
              },
              itemCount: _tips.length,
              itemBuilder: (context, index) {
                final tip = _tips[index];
                return Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Container(
                      width: 150,
                      height: 150,
                      decoration: BoxDecoration(
                        color: ElderlyFriendlyTheme.primaryColor.withOpacity(0.1),
                        shape: BoxShape.circle,
                      ),
                      child: Icon(
                        tip['icon'] as IconData,
                        size: 80,
                        color: ElderlyFriendlyTheme.primaryColor,
                      ),
                    ),
                    
                    const SizedBox(height: 32),
                    
                    Text(
                      tip['title'] as String,
                      style: const TextStyle(
                        fontSize: 28,
                        fontWeight: FontWeight.bold,
                      ),
                      textAlign: TextAlign.center,
                    ),
                    
                    const SizedBox(height: 16),
                    
                    Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 32),
                      child: Text(
                        tip['description'] as String,
                        style: const TextStyle(
                          fontSize: 20,
                          height: 1.5,
                        ),
                        textAlign: TextAlign.center,
                      ),
                    ),
                  ],
                );
              },
            ),
          ),
          
          const SizedBox(height: 24),
          
          // Page Indicators
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: List.generate(
              _tips.length,
              (index) => Container(
                margin: const EdgeInsets.symmetric(horizontal: 4),
                width: _currentPage == index ? 32 : 12,
                height: 12,
                decoration: BoxDecoration(
                  color: _currentPage == index
                      ? ElderlyFriendlyTheme.primaryColor
                      : Colors.grey.shade300,
                  borderRadius: BorderRadius.circular(6),
                ),
              ),
            ),
          ),
          
          const SizedBox(height: 32),
          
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
                  onPressed: _currentPage == _tips.length - 1
                      ? widget.onNext
                      : () {
                          _pageController.nextPage(
                            duration: const Duration(milliseconds: 300),
                            curve: Curves.easeInOut,
                          );
                        },
                  style: ElevatedButton.styleFrom(
                    backgroundColor: ElderlyFriendlyTheme.primaryColor,
                    padding: const EdgeInsets.symmetric(vertical: 20),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                    ),
                  ),
                  child: Text(
                    _currentPage == _tips.length - 1 ? 'Finish' : 'Next Tip',
                    style: const TextStyle(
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

---

## Step 4.7: Completion Step

Create `frontend/lib/screens/onboarding/completion_step.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import 'package:confetti/confetti.dart';
import '../../core/theme/elderly_friendly_theme.dart';

class CompletionStep extends StatefulWidget {
  final VoidCallback onComplete;
  
  const CompletionStep({
    Key? key,
    required this.onComplete,
  }) : super(key: key);
  
  @override
  State<CompletionStep> createState() => _CompletionStepState();
}

class _CompletionStepState extends State<CompletionStep> {
  late ConfettiController _confettiController;
  
  @override
  void initState() {
    super.initState();
    _confettiController = ConfettiController(duration: const Duration(seconds: 3));
    
    // Start confetti animation
    Future.delayed(const Duration(milliseconds: 500), () {
      _confettiController.play();
    });
  }
  
  @override
  void dispose() {
    _confettiController.dispose();
    super.dispose();
  }
  
  @override
  Widget build(BuildContext context) {
    return Stack(
      children: [
        Padding(
          padding: const EdgeInsets.all(24.0),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              // Success Icon
              Container(
                width: 150,
                height: 150,
                decoration: BoxDecoration(
                  color: Colors.green.shade50,
                  shape: BoxShape.circle,
                ),
                child: const Icon(
                  Icons.check_circle,
                  size: 100,
                  color: Colors.green,
                ),
              ),
              
              const SizedBox(height: 40),
              
              // Title
              const Text(
                'You\'re All Set!',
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
                'KURO is ready to help you manage your medications',
                style: TextStyle(
                  fontSize: 22,
                  height: 1.5,
                ),
                textAlign: TextAlign.center,
              ),
              
              const SizedBox(height: 40),
              
              // Features Summary
              Container(
                padding: const EdgeInsets.all(24),
                decoration: BoxDecoration(
                  color: Colors.grey.shade50,
                  borderRadius: BorderRadius.circular(16),
                ),
                child: Column(
                  children: [
                    _buildFeature(Icons.notifications_active, 'Voice Reminders'),
                    const SizedBox(height: 16),
                    _buildFeature(Icons.family_restroom, 'Family Alerts'),
                    const SizedBox(height: 16),
                    _buildFeature(Icons.bar_chart, 'Progress Tracking'),
                    const SizedBox(height: 16),
                    _buildFeature(Icons.mic, 'Voice Assistant'),
                  ],
                ),
              ),
              
              const Spacer(),
              
              // Start Button
              SizedBox(
                width: double.infinity,
                child: ElevatedButton(
                  onPressed: widget.onComplete,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: ElderlyFriendlyTheme.primaryColor,
                    padding: const EdgeInsets.symmetric(vertical: 20),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                    ),
                  ),
                  child: const Text(
                    'Start Using KURO',
                    style: TextStyle(
                      fontSize: 24,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),
        
        // Confetti
        Align(
          alignment: Alignment.topCenter,
          child: ConfettiWidget(
            confettiController: _confettiController,
            blastDirectionality: BlastDirectionality.explosive,
            particleDrag: 0.05,
            emissionFrequency: 0.05,
            numberOfParticles: 50,
            gravity: 0.05,
            shouldLoop: false,
            colors: const [
              Colors.green,
              Colors.blue,
              Colors.pink,
              Colors.orange,
              Colors.purple,
            ],
          ),
        ),
      ],
    );
  }
  
  Widget _buildFeature(IconData icon, String text) {
    return Row(
      children: [
        Icon(
          icon,
          size: 32,
          color: ElderlyFriendlyTheme.primaryColor,
        ),
        const SizedBox(width: 16),
        Text(
          text,
          style: const TextStyle(
            fontSize: 20,
            fontWeight: FontWeight.w500,
          ),
        ),
      ],
    );
  }
}
\`\`\`

---

## Step 5: Add Confetti Package (Optional)

If you want the celebration animation, add to `pubspec.yaml`:

\`\`\`yaml
dependencies:
  confetti: ^0.7.0
\`\`\`

Or create a simpler version without confetti:

\`\`\`dart
// In CompletionStep, remove confetti imports and widget
// Just show the success screen without animation
\`\`\`

---

## Step 6: Register Provider in main.dart

Update `frontend/lib/main.dart`:

\`\`\`dart
import 'package:provider/provider.dart';
import 'providers/onboarding_provider.dart';

void main() {
  runApp(
    MultiProvider(
      providers: [
        // Existing providers...
        ChangeNotifierProvider(create: (_) => OnboardingProvider()),
      ],
      child: MyApp(),
    ),
  );
}
\`\`\`

---

## Step 7: Launch Onboarding

Add to your app's entry point (e.g., splash screen or main.dart):

\`\`\`dart
// Check if user has completed onboarding
final hasCompletedOnboarding = await checkOnboardingStatus();

if (!hasCompletedOnboarding) {
  Navigator.pushReplacement(
    context,
    MaterialPageRoute(
      builder: (context) => OnboardingFlow(
        userId: 'user_123',
        onComplete: () {
          // Navigate to home screen
          Navigator.pushReplacement(
            context,
            MaterialPageRoute(
              builder: (context) => HomeScreen(),
            ),
          );
        },
      ),
    ),
  );
}
\`\`\`

---

## 🧪 Testing Checklist

Test each step:

- [ ] Welcome step displays correctly
- [ ] Language selection works
- [ ] Consent step integrates properly
- [ ] Profile form validates correctly
- [ ] Family contacts can be added or skipped
- [ ] Tutorial tips swipe correctly
- [ ] Completion screen shows celebration
- [ ] Progress bar updates correctly
- [ ] Back button works on each step
- [ ] Skip button works where applicable
- [ ] API calls succeed
- [ ] Navigation to home screen works
- [ ] Large buttons (60x60 dp)
- [ ] High contrast text
- [ ] Works on small screens
- [ ] Works on large screens

---

## ✅ Completion Checklist

- [ ] OnboardingService created
- [ ] OnboardingProvider created
- [ ] OnboardingFlow created
- [ ] WelcomeStep created
- [ ] LanguageStep created
- [ ] ConsentStep created (reuses ConsentScreen)
- [ ] ProfileStep created
- [ ] FamilyContactsStep created
- [ ] TutorialStep created
- [ ] CompletionStep created
- [ ] Provider registered in main.dart
- [ ] Onboarding launch logic added
- [ ] All steps tested
- [ ] Progress bar works
- [ ] Navigation works
- [ ] API integration works
- [ ] Elderly-friendly design verified

---

## 🎉 Done!

Your complete onboarding flow is ready! Users will have a smooth, guided experience when they first use KURO.

**Time spent**: 3-4 hours  
**Files created**: 10  
**Lines of code**: ~1,500

**Next**: Move to Agora Voice UI or Localization implementation!
