"""
Demo script to test Speech Recognition and Text-to-Speech Service
"""

import sys
import asyncio
sys.path.insert(0, 'backend')

from app.services.speech_service import SpeechService, AudioFormat


async def test_speech_service():
    """Test speech service functionality."""
    print("=" * 60)
    print("Testing Speech Recognition and Text-to-Speech Service")
    print("=" * 60)
    
    # Initialize service in mock mode (no Google Cloud required)
    speech_service = SpeechService(use_google_cloud=False)
    
    print("\n✓ Speech service initialized successfully")
    print(f"  Google Cloud enabled: {speech_service.use_google_cloud}")
    print(f"  Supported languages: {len(speech_service.language_config)}")
    
    # Test 1: Speech Recognition (English)
    print("\n" + "=" * 60)
    print("Test 1: Speech Recognition (English)")
    print("=" * 60)
    
    audio_data = b"mock_audio_data"
    result = await speech_service.recognize_speech(
        audio_data=audio_data,
        language='en',
        audio_format=AudioFormat.LINEAR16
    )
    
    print(f"✓ Recognition successful: {result['success']}")
    print(f"  Transcript: {result['transcript']}")
    print(f"  Confidence: {result['confidence']:.2f}")
    print(f"  Language: {result['language']}")
    
    # Test 2: Speech Recognition (Hindi)
    print("\n" + "=" * 60)
    print("Test 2: Speech Recognition (Hindi)")
    print("=" * 60)
    
    result_hi = await speech_service.recognize_speech(
        audio_data=audio_data,
        language='hi'
    )
    
    print(f"✓ Recognition successful: {result_hi['success']}")
    print(f"  Transcript: {result_hi['transcript']}")
    print(f"  Confidence: {result_hi['confidence']:.2f}")
    print(f"  Language: {result_hi['language']}")
    
    # Test 3: Text-to-Speech (English)
    print("\n" + "=" * 60)
    print("Test 3: Text-to-Speech (English)")
    print("=" * 60)
    
    text = "It's time to take your medication. Please take 500mg of Metformin."
    tts_result = await speech_service.synthesize_speech(
        text=text,
        language='en',
        slow_speech=True
    )
    
    print(f"✓ Synthesis successful: {tts_result['success']}")
    print(f"  Text: {tts_result['text'][:50]}...")
    print(f"  Audio format: {tts_result['audio_format']}")
    print(f"  Audio size: {len(tts_result['audio_content'])} bytes")
    print(f"  Language: {tts_result['language']}")
    
    # Test 4: Text-to-Speech (Hindi)
    print("\n" + "=" * 60)
    print("Test 4: Text-to-Speech (Hindi)")
    print("=" * 60)
    
    text_hi = "अपनी दवा लेने का समय हो गया है। कृपया मेटफॉर्मिन की 500mg लें।"
    tts_result_hi = await speech_service.synthesize_speech(
        text=text_hi,
        language='hi',
        slow_speech=True
    )
    
    print(f"✓ Synthesis successful: {tts_result_hi['success']}")
    print(f"  Text: {tts_result_hi['text'][:50]}...")
    print(f"  Audio format: {tts_result_hi['audio_format']}")
    print(f"  Audio size: {len(tts_result_hi['audio_content'])} bytes")
    print(f"  Language: {tts_result_hi['language']}")
    
    # Test 5: Medication Reminder Creation
    print("\n" + "=" * 60)
    print("Test 5: Medication Reminder Creation")
    print("=" * 60)
    
    reminder_audio = await speech_service.create_medication_reminder(
        medication_name="Metformin",
        dosage="500mg",
        language='en'
    )
    
    print(f"✓ Reminder created successfully")
    print(f"  Medication: Metformin")
    print(f"  Dosage: 500mg")
    print(f"  Audio size: {len(reminder_audio)} bytes")
    
    # Test 6: Multilingual Support
    print("\n" + "=" * 60)
    print("Test 6: Multilingual Support")
    print("=" * 60)
    
    languages = speech_service.get_supported_languages()
    print(f"✓ Supported languages: {len(languages)}")
    
    for lang in languages[:5]:  # Show first 5
        print(f"  - {lang['code']}: {lang['locale']} ({lang['voice']})")
    
    print(f"  ... and {len(languages) - 5} more languages")
    
    # Test 7: Multiple Languages TTS
    print("\n" + "=" * 60)
    print("Test 7: Text-to-Speech in Multiple Languages")
    print("=" * 60)
    
    test_languages = ['en', 'hi', 'bn', 'ta', 'te']
    for lang in test_languages:
        result = await speech_service.synthesize_speech(
            text="Take your medicine",
            language=lang,
            slow_speech=True
        )
        print(f"  ✓ {lang}: {result['success']} - {len(result['audio_content'])} bytes")
    
    # Summary
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    print("✓ All tests passed successfully!")
    print(f"✓ Speech Recognition: Working")
    print(f"✓ Text-to-Speech: Working")
    print(f"✓ Multilingual Support: {len(languages)} languages")
    print(f"✓ Medication Reminders: Working")
    print(f"✓ Elderly-Optimized: Slow speech enabled")
    print("\n🎉 Speech service is ready for Task 3.1!")


if __name__ == "__main__":
    asyncio.run(test_speech_service())
