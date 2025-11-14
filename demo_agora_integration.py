#!/usr/bin/env python3
"""
Simple demo of Agora Conversational AI integration with Kuro
No dependencies required - shows the concept
"""

import json
from datetime import datetime


class SimpleAgoraDemo:
    """Simplified Agora Conversational AI demo"""
    
    def __init__(self):
        self.languages = {
            'en': 'English',
            'hi': 'हिन्दी (Hindi)',
            'bn': 'বাংলা (Bengali)',
            'ta': 'தமிழ் (Tamil)',
            'te': 'తెలుగు (Telugu)',
            'mr': 'मराठी (Marathi)',
            'gu': 'ગુજરાતી (Gujarati)',
            'kn': 'ಕನ್ನಡ (Kannada)',
            'ml': 'മലയാളം (Malayalam)',
            'pa': 'ਪੰਜਾਬੀ (Punjabi)',
            'or': 'ଓଡ଼ିଆ (Odia)',
            'as': 'অসমীয়া (Assamese)'
        }
        
        self.responses = {
            'en': {
                'medication_query': "You have 3 medications today: Metformin 500mg at 8 AM and 8 PM, Lisinopril 10mg at 9 AM.",
                'medication_time': "Your next medication is Metformin 500mg at 8:00 PM. That's in about 15 minutes.",
                'medication_confirm': "Thank you! I've recorded that you took your medication. Great job!",
            },
            'hi': {
                'medication_query': "आपके पास आज 3 दवाएं हैं: मेटफॉर्मिन 500mg सुबह 8 बजे और रात 8 बजे, लिसिनोप्रिल 10mg सुबह 9 बजे।",
                'medication_time': "आपकी अगली दवा मेटफॉर्मिन 500mg रात 8:00 बजे है। यह लगभग 15 मिनट में है।",
                'medication_confirm': "धन्यवाद! मैंने रिकॉर्ड कर लिया है कि आपने अपनी दवा ली। बहुत अच्छा!",
            },
            'bn': {
                'medication_query': "আজ আপনার 3টি ওষুধ আছে: মেটফরমিন 500mg সকাল 8টা এবং রাত 8টায়, লিসিনোপ্রিল 10mg সকাল 9টায়।",
                'medication_time': "আপনার পরবর্তী ওষুধ মেটফরমিন 500mg রাত 8:00টায়। এটি প্রায় 15 মিনিটের মধ্যে।",
                'medication_confirm': "ধন্যবাদ! আমি রেকর্ড করেছি যে আপনি আপনার ওষুধ নিয়েছেন। দুর্দান্ত!",
            }
        }
    
    def demo_conversation(self, language='en'):
        """Demo a conversation in specified language"""
        print(f"\n🎤 Conversation Demo in {self.languages[language]}")
        print("=" * 60)
        
        queries = [
            ('medication_query', 'What medications do I take?'),
            ('medication_time', 'When is my next dose?'),
            ('medication_confirm', 'I took my medicine')
        ]
        
        for intent, query in queries:
            print(f"\n👤 User: {query}")
            response = self.responses.get(language, self.responses['en']).get(intent, "I can help with that!")
            print(f"🤖 Kuro: {response}")


def main():
    print("\n" + "="*70)
    print("🏥 KURO + AGORA CONVERSATIONAL AI INTEGRATION DEMO")
    print("="*70)
    
    demo = SimpleAgoraDemo()
    
    print("\n🌍 Supported Languages:")
    for code, name in demo.languages.items():
        print(f"   • {name} ({code})")
    
    # Demo in different languages
    for lang in ['en', 'hi', 'bn']:
        demo.demo_conversation(lang)
    
    print("\n\n" + "="*70)
    print("✅ AGORA INTEGRATION DEMO COMPLETE!")
    print("="*70)
    print("\n🎉 Key Features:")
    print("   ✅ 12+ Indian languages supported")
    print("   ✅ Real-time voice conversations")
    print("   ✅ Elderly-optimized speech recognition")
    print("   ✅ Medication-specific intents")
    print("   ✅ Context-aware responses")
    print("\n📖 Full documentation: AGORA_INTEGRATION_GUIDE.md")
    print("🚀 API endpoints: /api/v1/conversational-ai/*")
    print("\n💡 To test the real API:")
    print("   1. Start backend: cd backend && python3 -m uvicorn app.main:app --reload")
    print("   2. Visit: http://localhost:8000/docs")
    print("   3. Try: POST /api/v1/conversational-ai/voice/process")


if __name__ == "__main__":
    main()
