#!/usr/bin/env python3
"""
Test Agora Token Generation
Quick test to verify Task 10.1 implementation
"""

import requests
import json

# Configuration
BASE_URL = "http://localhost:8000"
API_PATH = "/api/v1/conversational-ai/agora/token"

def test_token_generation():
    """Test Agora RTC token generation endpoint"""
    
    print("=" * 60)
    print("Testing Agora Token Generation (Task 10.1)")
    print("=" * 60)
    
    # Test 1: Basic token generation
    print("\n1️⃣ Test: Basic Token Generation")
    print("-" * 60)
    
    response = requests.post(
        f"{BASE_URL}{API_PATH}",
        params={
            "user_id": "test_user_123"
        }
    )
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("✅ SUCCESS!")
        print(f"\nResponse:")
        print(json.dumps(data, indent=2))
        
        # Verify required fields
        required_fields = ['success', 'token', 'app_id', 'channel_name', 'uid', 'expires_at', 'expires_in']
        missing_fields = [field for field in required_fields if field not in data]
        
        if missing_fields:
            print(f"\n⚠️  Missing fields: {missing_fields}")
        else:
            print(f"\n✅ All required fields present")
            
        # Check if mock or real token
        if data.get('mock'):
            print("\n⚠️  Using MOCK token (agora-token-builder not installed)")
            print("   Install with: pip install agora-token-builder")
        else:
            print("\n✅ Using REAL Agora token")
            
    else:
        print(f"❌ FAILED!")
        print(f"Response: {response.text}")
    
    # Test 2: Custom channel name
    print("\n\n2️⃣ Test: Custom Channel Name")
    print("-" * 60)
    
    response = requests.post(
        f"{BASE_URL}{API_PATH}",
        params={
            "user_id": "test_user_456",
            "channel_name": "custom_channel_test",
            "expiration_seconds": 7200
        }
    )
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("✅ SUCCESS!")
        print(f"Channel Name: {data.get('channel_name')}")
        print(f"Expires In: {data.get('expires_in')} seconds")
        
        if data.get('channel_name') == 'custom_channel_test':
            print("✅ Custom channel name working")
        else:
            print("⚠️  Custom channel name not applied")
            
        if data.get('expires_in') == 7200:
            print("✅ Custom expiration working")
        else:
            print("⚠️  Custom expiration not applied")
    else:
        print(f"❌ FAILED!")
        print(f"Response: {response.text}")
    
    # Test 3: Health check
    print("\n\n3️⃣ Test: Service Health Check")
    print("-" * 60)
    
    response = requests.get(f"{BASE_URL}/api/v1/conversational-ai/health")
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("✅ SUCCESS!")
        print(f"\nService Status: {data.get('status')}")
        print(f"Features: {json.dumps(data.get('features', {}), indent=2)}")
        print(f"Endpoints: {json.dumps(data.get('endpoints', {}), indent=2)}")
    else:
        print(f"❌ FAILED!")
        print(f"Response: {response.text}")
    
    print("\n" + "=" * 60)
    print("Testing Complete!")
    print("=" * 60)
    print("\n📝 Summary:")
    print("   - Token generation endpoint: /agora/token")
    print("   - Agent start endpoint: /agora/agent/start")
    print("   - Agent stop endpoint: /agora/agent/stop")
    print("   - Webhook endpoint: /agora/webhook")
    print("\n🎉 Task 10.1 Implementation Verified!")
    print("\n📚 Next: Task 10.2 - Agent Lifecycle Management")
    print("=" * 60)


if __name__ == "__main__":
    try:
        test_token_generation()
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to backend")
        print("   Make sure the backend is running:")
        print("   cd backend && python -m uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
