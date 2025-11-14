# 🎨 Flutter UI Implementation Guide

**Complete guide to implement the missing 10% of Flutter UI**

---

## 📋 Overview

You need to implement 4 main UI components:
1. **Consent Screen** (2-3 hours)
2. **Onboarding Flow** (3-4 hours)
3. **Agora Voice UI** (3-4 hours)
4. **Localization Integration** (2-3 hours)

**Total Time**: 10-15 hours

---

## 🎯 Implementation Order

### Day 1 (5-7 hours):
1. Consent Screen (2-3 hours)
2. Onboarding Flow Part 1 (3-4 hours)

### Day 2 (5-7 hours):
3. Onboarding Flow Part 2 (2 hours)
4. Agora Voice UI (3-4 hours)

### Day 3 (3-5 hours):
5. Localization Integration (2-3 hours)
6. Testing & Polish (2 hours)

---

## 📁 File Structure

Create these new files in your Flutter project:

\`\`\`
frontend/lib/
├── screens/
│   ├── consent/
│   │   └── consent_screen.dart          ← NEW
│   ├── onboarding/
│   │   ├── onboarding_flow.dart         ← NEW
│   │   ├── welcome_step.dart            ← NEW
│   │   ├── language_step.dart           ← NEW
│   │   ├── consent_step.dart            ← NEW
│   │   ├── profile_step.dart            ← NEW
│   │   └── completion_step.dart         ← NEW
│   └── agora_voice/
│       └── agora_voice_screen.dart      ← NEW
├── services/
│   ├── consent_service.dart             ← NEW
│   ├── onboarding_service.dart          ← NEW
│   ├── agora_service.dart               ← NEW (enhance existing)
│   └── localization_service.dart        ← NEW
└── providers/
    ├── consent_provider.dart            ← NEW
    └── onboarding_provider.dart         ← NEW
\`\`\`

---

## 🚀 Quick Start

### Step 1: Update pubspec.yaml

Add these dependencies:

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
  shared_preferences: ^2.2.2
\`\`\`

Run:
\`\`\`bash
cd frontend
flutter pub get
\`\`\`

### Step 2: Follow Implementation Guides

Each section below has:
- ✅ Complete code
- ✅ API integration
- ✅ Error handling
- ✅ Elderly-friendly design

---

## 📚 Detailed Implementation Guides

See the following files for complete implementation:

1. **`FLUTTER_CONSENT_SCREEN.md`** - Consent screen implementation
2. **`FLUTTER_ONBOARDING_FLOW.md`** - Onboarding flow implementation
3. **`FLUTTER_AGORA_VOICE.md`** - Agora voice UI implementation
4. **`FLUTTER_LOCALIZATION.md`** - Localization integration

---

## 🎨 Design Guidelines

### Elderly-Friendly Design Principles:

1. **Large Touch Targets**
   - Minimum 60x60 dp for buttons
   - Extra padding around interactive elements

2. **High Contrast**
   - Use existing `ElderlyFriendlyTheme`
   - Dark text on light backgrounds
   - Clear visual hierarchy

3. **Simple Navigation**
   - One action per screen
   - Clear back buttons
   - Progress indicators

4. **Large Text**
   - Minimum 18sp for body text
   - 24sp+ for headings
   - Bold for emphasis

5. **Voice Feedback**
   - Speak button labels
   - Confirm actions verbally
   - Error messages in voice

---

## 🔌 API Integration Pattern

All screens follow this pattern:

\`\`\`dart
// 1. Import service
import 'package:app/services/consent_service.dart';

// 2. Create service instance
final consentService = ConsentService();

// 3. Call API
try {
  final result = await consentService.grantConsent(
    userId: 'user_123',
    consentType: 'voice_processing',
  );
  
  if (result['success']) {
    // Handle success
  }
} catch (e) {
  // Handle error
}
\`\`\`

---

## 🧪 Testing Checklist

For each screen, test:

- [ ] Loads correctly
- [ ] API calls work
- [ ] Error handling works
- [ ] Navigation works
- [ ] Back button works
- [ ] Large buttons (60x60 dp minimum)
- [ ] High contrast text
- [ ] Voice feedback (if applicable)
- [ ] Works offline (graceful degradation)
- [ ] Works on small screens
- [ ] Works on large screens

---

## 📊 Progress Tracking

Track your progress:

\`\`\`
Day 1:
[ ] Consent screen implemented
[ ] Consent screen tested
[ ] Onboarding flow structure created
[ ] Welcome step implemented
[ ] Language step implemented

Day 2:
[ ] Consent step implemented
[ ] Profile step implemented
[ ] Completion step implemented
[ ] Onboarding flow tested
[ ] Agora voice UI implemented
[ ] Agora voice UI tested

Day 3:
[ ] Localization service created
[ ] Language selector implemented
[ ] All screens use localization
[ ] End-to-end testing complete
[ ] Bug fixes complete
\`\`\`

---

## 🎯 Success Criteria

Your implementation is complete when:

1. ✅ All 4 components implemented
2. ✅ All API calls working
3. ✅ All screens tested
4. ✅ Elderly-friendly design verified
5. ✅ No critical bugs
6. ✅ Smooth navigation
7. ✅ Voice feedback working
8. ✅ Offline graceful degradation

---

## 📞 Quick Reference

### Backend APIs:

**Consent API** (`http://localhost:8000/api/v1/consent`)
- `POST /grant` - Grant consent
- `POST /revoke` - Revoke consent
- `GET /status/{user_id}` - Get all consents

**Onboarding API** (`http://localhost:8000/api/v1/onboarding`)
- `POST /start/{user_id}` - Start onboarding
- `POST /complete-step` - Complete step
- `GET /progress/{user_id}` - Get progress

**Agora API** (`http://localhost:8000/api/v1/conversational-ai`)
- `POST /token` - Get RTC token
- `POST /agent/start` - Start agent
- `POST /agent/stop` - Stop agent

---

## 🚀 Next Steps

1. Read `FLUTTER_CONSENT_SCREEN.md`
2. Implement consent screen
3. Test consent screen
4. Move to next component

**Let's get started!** 🎉
