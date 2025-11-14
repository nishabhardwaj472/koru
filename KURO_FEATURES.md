# Kuro - Your Friendly Health Assistant

## Overview
Kuro is a comprehensive voice-enabled health assistant specifically designed for elderly users in India. The app features a beautiful purple theme with an intuitive interface optimized for accessibility and ease of use.

## Core Features

### 1. Voice-First Interaction
- **Voice-to-Voice Mode**: Natural conversation with soothing voices
- **Three Voice Options**:
  - Female - Soothing & Gentle (higher pitch, slower rate for comfort)
  - Male - Calm & Reassuring (lower pitch, steady rate)
  - Female - Soft & Meditative (medium pitch, very slow for relaxation)
- **Automatic Voice Recognition**: Hindi/Hinglish support
- **Real-time Transcription**: See what you're saying
- **Conversational AI**: Natural language understanding of health queries

### 2. Medication Management
- **Smart Reminders**: Time-based notifications with voice alerts
- **Medication Tracking**: Log doses taken/missed
- **Adherence Reports**: Track your medication compliance (94% this week example)
- **Dosage Information**: Clear instructions for each medication
- **Purpose & Doctor Info**: Know why you're taking each medication
- **Multiple Frequencies**: Daily, weekly, or as-needed scheduling

### 3. Health Dashboard
- **Sonika's Health Profile**: Real user data example
- **Current Medications**: Metformin, Lisinopril, Atorvastatin tracked
- **Health Metrics**: Blood pressure, blood sugar, weight, BMI
- **Recovery Timeline**: 18-month health journey visualization
- **At-a-Glance Status**: Quick view of health conditions

### 4. Health Logging
- **Symptom Tracking**: Log symptoms with severity levels
- **Measurements**: Blood pressure, blood sugar, weight, heart rate, oxygen
- **Doctor Visits**: Document consultations with diagnosis
- **Nutrition Tracking**: Log meals and nutritional intake
- **Exercise Logging**: Track activity with intensity and calories

### 5. Additional Features Ready to Integrate
- **Prescription Scanner**: OCR to upload prescriptions (📸)
- **Health Reports**: Generate 3-month summaries and trend analysis (📋)
- **Family Contacts**: Emergency contacts and care coordinators (👨‍👩‍👧)
- **Health Timeline**: Chronological view of all health events
- **Settings**: Language, font size, notifications, dark mode
- **Onboarding**: OTP login, profile setup, allergies, consent

## Design System

### Color Scheme (Purple-Based)
- **Primary**: Purple (#9333EA)
- **Secondary**: Lighter Purple
- **Accent**: Lavender tones
- **Backgrounds**: White with purple gradients
- **Dark Mode**: Slate with purple accents

### Accessibility Features
- **Large Fonts**: 24px+ for primary text
- **High Contrast**: Purple on white/dark backgrounds
- **Voice Commands**: Hands-free operation
- **Simple Navigation**: 5-tab main interface
- **Emoji Icons**: Visual reinforcement for tabs
- **Clear Language**: Hinglish support for accessibility

## Safety Features

### Critical Safety Rules
- ⚠️ **NOT a Doctor**: Clear disclaimer on all medical queries
- 👨‍⚕️ **Doctor Consultation**: Always recommends professional medical advice
- 🚨 **Allergy Tracking**: Prevents medication conflicts
- ✅ **User Consent**: Explicit permissions for features
- 🔒 **Data Privacy**: User health data security

## Conversational AI

### Intelligent Responses
Kuro understands and responds to:
- **Greetings**: "Hi", "Hello", "Namaste"
- **Medications**: Questions about doses, timing, side effects
- **Health Data**: Blood pressure, blood sugar inquiries
- **Symptoms**: Fatigue, headache, pain reporting
- **Encouragement**: Positive reinforcement for compliance

### Example Conversations
\`\`\`
User: "What medications do I have?"
Kuro: "I can help you with your medications. Would you like to know about your next dose or add a new medication?"

User: "My blood pressure is 140/90"
Kuro: "Blood pressure monitoring is great for your heart health. What's your reading today?"

User: "I have a headache"
Kuro: "I'm here to listen. Can you tell me more about what you're experiencing?"
\`\`\`

## Voice Options Details

### Female - Soothing & Gentle
- **Pitch**: 1.2 (higher, more comforting)
- **Rate**: 0.8 (slower for easier comprehension)
- **Volume**: 0.9 (comfortable listening level)
- **Best for**: Users seeking calm reassurance

### Male - Calm & Reassuring
- **Pitch**: 0.8 (deeper, authoritative but gentle)
- **Rate**: 0.85 (standard with slight slowdown)
- **Volume**: 0.9 (consistent with other voices)
- **Best for**: Users preferring stable, steady guidance

### Female - Soft & Meditative
- **Pitch**: 1.1 (gentle, meditative tone)
- **Rate**: 0.75 (very slow for reflection)
- **Volume**: 0.85 (subtle, non-intrusive)
- **Best for**: Users with hearing difficulties or preference for very slow speech

## Technology Stack

- **Frontend**: Next.js 16 with React 19
- **Styling**: Tailwind CSS v4 with custom design tokens
- **Voice Recognition**: Web Speech API
- **Text-to-Speech**: Web Speech Synthesis API
- **State Management**: React hooks
- **Dark Mode**: Built-in support with Tailwind

## User Data Example

### Sonika Juyal (Test User)
- **Age**: 40 years
- **Height**: 160 cm
- **Weight**: 65 kg
- **Conditions**: Hypertension
- **Allergies**: Ibuprofen
- **Current Medications**:
  - Metformin (Diabetes)
  - Lisinopril (Hypertension)
  - Atorvastatin (Cholesterol)

## Getting Started

1. **Home Screen**: View greeting and daily progress
2. **Voice Tab**: Start voice conversation or voice-to-voice mode
3. **Health Tab**: Check your health profile and metrics
4. **Meds Tab**: View today's medication schedule
5. **Log Tab**: Record new health events

## Safety Disclaimer
Kuro is not a doctor. Always consult your healthcare provider for medical advice. This app is designed to help track medications and health data, not provide medical diagnosis or treatment recommendations.
