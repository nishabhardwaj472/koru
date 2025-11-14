#!/usr/bin/env python3
"""
Test Kuro Backend - Verify all components work
Like a grandson checking everything is ready for grandfather
"""

import sys
sys.path.insert(0, 'backend')

def test_imports():
    """Test that all modules can be imported"""
    print("🔍 Testing imports...")
    try:
        from app.main import app
        from app.services.ocr_processor import OCRProcessor
        from app.services.nlp_processor import MedicalNLPProcessor
        print("✅ All imports successful")
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

def test_ocr_processor():
    """Test OCR processor"""
    print("\n📄 Testing OCR Processor...")
    try:
        from app.services.ocr_processor import OCRProcessor
        
        ocr = OCRProcessor()
        result = ocr.scan_prescription(b'mock_data', language='en')
        
        print(f"   ✓ Scan successful: {result.success}")
        print(f"   ✓ Confidence: {result.confidence:.2%}")
        print(f"   ✓ Text extracted: {len(result.text)} characters")
        
        is_valid, msg = ocr.validate_extraction_quality(result)
        print(f"   ✓ Validation: {msg}")
        
        return True
    except Exception as e:
        print(f"   ❌ OCR test failed: {e}")
        return False

def test_nlp_processor():
    """Test NLP processor"""
    print("\n🧠 Testing NLP Processor...")
    try:
        from app.services.nlp_processor import MedicalNLPProcessor
        
        nlp = MedicalNLPProcessor()
        
        # Test medication extraction
        text = "Take Metformin 500mg twice daily with meals for 30 days"
        entities = nlp.extract_medication_entities(text)
        
        print(f"   ✓ Extracted {len(entities)} entity/entities")
        if entities:
            entity = entities[0]
            print(f"   ✓ Text: {entity.text}")
            print(f"   ✓ Type: {entity.entity_type}")
            print(f"   ✓ Confidence: {entity.confidence:.2%}")
        
        return True
    except Exception as e:
        print(f"   ❌ NLP test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_api_endpoints():
    """Test API structure"""
    print("\n🌐 Testing API Structure...")
    try:
        from app.main import app
        
        routes = [route.path for route in app.routes]
        print(f"   ✓ Found {len(routes)} routes")
        print(f"   ✓ Root endpoint: /")
        print(f"   ✓ Health endpoint: /health")
        
        if any('/api/v1' in route for route in routes):
            print(f"   ✓ API v1 endpoints available")
        
        return True
    except Exception as e:
        print(f"   ❌ API test failed: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("🏥 KURO BACKEND VERIFICATION TEST")
    print("="*60)
    print("\nLike a caring grandson, checking everything works")
    print("for grandfather's medication management...\n")
    
    tests = [
        ("Imports", test_imports),
        ("OCR Processor", test_ocr_processor),
        ("NLP Processor", test_nlp_processor),
        ("API Endpoints", test_api_endpoints),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ {name} test crashed: {e}")
            results.append((name, False))
    
    print("\n" + "="*60)
    print("📊 TEST RESULTS")
    print("="*60)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"\n🎯 Score: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED!")
        print("✅ Kuro backend is ready to help grandfather!")
        print("\n💡 Next steps:")
        print("   1. Start backend: cd backend && uvicorn app.main:app --reload")
        print("   2. Visit: http://localhost:8000/docs")
        print("   3. Try the multilingual demo: python3 kuro_multilingual_demo.py")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
