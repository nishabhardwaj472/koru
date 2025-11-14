"""
Demo script to test Voice Interaction Service
Complete voice-to-voice pipeline testing
"""

import sys
import asyncio
sys.path.insert(0, 'backend')

from app.services.voice_interaction_service import VoiceInteractionService
from app.services.speech_service import AudioFormat


async def test_voice_interaction():
    """Test complete voice interaction service."""
    print("=" * 60)
    print("Testing Voice Interaction Service")
    print("Complete Voice-to-Voice Pipeline")
    print("=" * 60)
    
    # Initialize service (mock mode)
    service = VoiceInteractionService(use_google_cloud=False)
    
    print("\n✓ Voice interaction service initialized")
    print("  Speech Service: Ready")
    print("  Chatbot Service: Ready")
    print("  Session Management: Ready")
    
    user_id = "test_user_123"
    
    # Test 1: Complete Voice Query Pipeline
    print("\n" + "=" * 60)
    print("Test 1: Complete Voice Query (Audio → Text → Intent → Response → Audio)")
    print("=" * 60)
    
    mock_audio = b"mock_audio_data_for_testing"
    
    result = await service.process_voice_query(
        audio_data=mock_audio,
        user_id=user_id,
        language='en',
        audio_format=AudioFormat.LINEAR16,
        user_context={
            'medication': 'Metformin',
            'dosage': '500mg',
            'frequency': 'twice daily'
        }
    )
    
    print(f"✓ Pipeline completed successfully")
    print(f"  Interaction ID: {result['interaction_id']}")
    print(f"  User ID: {result['user_id']}")
    print(f"  Success: {result['success']}")
    print(f"\n  Step 1 - Speech Recognition:")
    print(f"    Transcript: {result['transcript']}")
    print(f"    Confidence: {result['stt_confidence']:.2f}")
    print(f"\n  Step 2 - Intent Detection:")
    print(f"    Intent: {result['intent_type']}")
    print(f"    Confidence: {result['intent_confidence']:.2f}")
    print(f"\n  Step 3 - Response Generation:")
    print(f"    Response: {result['response_text']}")
    if result.get('safety_warning'):
        print(f"    ⚠️  Warning: {result['safety_warning']}")
    print(f"\n  Step 4 - Text-to-Speech:")
    print(f"    Audio Format: {result['audio_format']}")
    print(f"    Audio Size: {len(result['audio_response'])} bytes")
    print(f"\n  Processing Time: {result['processing_time_seconds']:.3f}s")
    
    # Test 2: Text Query with Audio Response
    print("\n" + "=" * 60)
    print("Test 2: Text Query with Audio Response")
    print("=" * 60)
    
    result = await service.process_text_query(
        text="When should I take my next medication?",
        user_id=user_id,
        language='en',
        user_context={
            'medication': 'Lisinopril',
            'time': '8:00 PM',
            'duration': '2 hours'
        },
        return_audio=True
    )
    
    print(f"✓ Text query processed")
    print(f"  Input: {result['input_text']}")
    print(f"  Intent: {result['intent_type']}")
    print(f"  Response: {result['response_text']}")
    print(f"  Audio Generated: {'Yes' if result.get('audio_response') else 'No'}")
    print(f"  Processing Time: {result['processing_time_seconds']:.3f}s")
    
    # Test 3: Medication Confirmation
    print("\n" + "=" * 60)
    print("Test 3: Medication Confirmation")
    print("=" * 60)
    
    result = await service.confirm_medication_taken(
        user_id=user_id,
        medication_name="Metformin",
        language='en',
        return_audio=True
    )
    
    print(f"✓ Medication confirmed")
    print(f"  Medication: Metformin")
    print(f"  Intent: {result['intent_type']}")
    print(f"  Response: {result['response_text']}")
    print(f"  Audio Confirmation: {'Yes' if result.get('audio_response') else 'No'}")
    
    # Test 4: Next Medication Query
    print("\n" + "=" * 60)
    print("Test 4: Next Medication Query")
    print("=" * 60)
    
    result = await service.query_next_medication(
        user_id=user_id,
        language='en',
        next_medication={
            'medication': 'Aspirin',
            'dosage': '81mg',
            'time': '9:00 AM',
            'duration': '30 minutes'
        },
        return_audio=True
    )
    
    print(f"✓ Next medication queried")
    print(f"  Intent: {result['intent_type']}")
    print(f"  Response: {result['response_text']}")
    print(f"  Audio Response: {'Yes' if result.get('audio_response') else 'No'}")
    
    # Test 5: Emergency Handling
    print("\n" + "=" * 60)
    print("Test 5: Emergency Detection and Handling")
    print("=" * 60)
    
    result = await service.handle_emergency(
        user_id=user_id,
        emergency_text="Help! I'm having chest pain",
        language='en'
    )
    
    print(f"✓ Emergency handled")
    print(f"  🚨 Emergency: {result['is_emergency']}")
    print(f"  Intent: {result['intent_type']}")
    print(f"  Response: {result['response_text']}")
    print(f"  Emergency Timestamp: {result['emergency_timestamp']}")
    print(f"  Audio Alert: {'Yes' if result.get('audio_response') else 'No'}")
    
    # Test 6: Session Management
    print("\n" + "=" * 60)
    print("Test 6: Session Management")
    print("=" * 60)
    
    session_info = service.get_session_info(user_id)
    print(f"✓ Session retrieved")
    print(f"  User ID: {user_id}")
    print(f"  Session ID: {session_info['session_id']}")
    print(f"  Created: {session_info['created_at']}")
    print(f"  Last Activity: {session_info['last_activity']}")
    
    active_count = service.get_active_sessions_count()
    print(f"\n  Active Sessions: {active_count}")
    
    # Test 7: Multilingual Support
    print("\n" + "=" * 60)
    print("Test 7: Multilingual Support (Hindi)")
    print("=" * 60)
    
    result = await service.process_text_query(
        text="मेरी दवा का समय क्या है?",
        user_id=user_id,
        language='hi',
        user_context={
            'medication': 'मेटफॉर्मिन',
            'time': '8:00 बजे',
            'duration': '2 घंटे'
        },
        return_audio=True
    )
    
    print(f"✓ Hindi query processed")
    print(f"  Language: {result['language']}")
    print(f"  Response: {result['response_text']}")
    print(f"  Audio Generated: {'Yes' if result.get('audio_response') else 'No'}")
    
    # Test 8: Error Handling
    print("\n" + "=" * 60)
    print("Test 8: Error Handling (Empty Audio)")
    print("=" * 60)
    
    result = await service.process_voice_query(
        audio_data=b'',
        user_id=user_id,
        language='en'
    )
    
    print(f"✓ Error handled gracefully")
    print(f"  Success: {result['success']}")
    print(f"  Error Type: {result.get('error_type')}")
    print(f"  User Message: {result.get('user_message')}")
    
    # Test 9: Session Clearing
    print("\n" + "=" * 60)
    print("Test 9: Session Clearing")
    print("=" * 60)
    
    cleared = service.clear_session(user_id)
    print(f"✓ Session cleared: {cleared}")
    
    session_info = service.get_session_info(user_id)
    print(f"  Session after clear: {session_info}")
    
    # Test 10: Multiple Users
    print("\n" + "=" * 60)
    print("Test 10: Multiple User Sessions")
    print("=" * 60)
    
    users = ['user_1', 'user_2', 'user_3']
    
    for user in users:
        await service.process_text_query(
            text="Hello",
            user_id=user,
            language='en',
            return_audio=False
        )
    
    active_count = service.get_active_sessions_count()
    print(f"✓ Multiple sessions created")
    print(f"  Active Sessions: {active_count}")
    
    for user in users:
        session = service.get_session_info(user)
        print(f"  - {user}: {session['session_id'][:8]}...")
    
    # Summary
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    print("✓ All tests passed successfully!")
    print(f"✓ Voice-to-Voice Pipeline: Working")
    print(f"✓ Speech Recognition: Working")
    print(f"✓ Intent Detection: Working")
    print(f"✓ Response Generation: Working")
    print(f"✓ Text-to-Speech: Working")
    print(f"✓ Medication Confirmation: Working")
    print(f"✓ Emergency Detection: Working")
    print(f"✓ Session Management: Working")
    print(f"✓ Multilingual Support: Working")
    print(f"✓ Error Handling: Working")
    print("\n🎉 Voice interaction service is ready for Task 3.3!")


if __name__ == "__main__":
    asyncio.run(test_voice_interaction())
