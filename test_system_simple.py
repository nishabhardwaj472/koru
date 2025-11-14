#!/usr/bin/env python3
"""
Simple KURO System Test (no external dependencies)
"""

import urllib.request
import json
import sys

def test_endpoint(url, name):
    """Test a single endpoint"""
    try:
        response = urllib.request.urlopen(url, timeout=5)
        data = json.loads(response.read().decode())
        print(f"✅ {name}: OK")
        return True
    except Exception as e:
        print(f"❌ {name}: FAILED - {e}")
        return False

def main():
    print("\n" + "="*60)
    print("🧪 KURO System Integration Test")
    print("="*60 + "\n")
    
    base_url = "http://localhost:8000"
    
    tests = [
        (f"{base_url}/health", "Health Check"),
        (f"{base_url}/", "Root Endpoint"),
        (f"{base_url}/api/v1/medications/health", "Medications API"),
        (f"{base_url}/api/v1/voice/health", "Voice API"),
        (f"{base_url}/api/v1/conversational-ai/health", "Agora API"),
        (f"{base_url}/api/v1/family-contacts/health", "Family Contacts API"),
        (f"{base_url}/api/v1/reminders/health", "Reminders API"),
        (f"{base_url}/api/v1/adherence/health", "Adherence API"),
    ]
    
    passed = 0
    failed = 0
    
    for url, name in tests:
        if test_endpoint(url, name):
            passed += 1
        else:
            failed += 1
    
    print("\n" + "="*60)
    print(f"📊 Results: {passed} passed, {failed} failed")
    print(f"Success Rate: {(passed/len(tests)*100):.1f}%")
    print("="*60 + "\n")
    
    return failed == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
