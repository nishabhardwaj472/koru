#!/usr/bin/env python3
"""
Test script to verify SwasthAI local setup
"""

import sys
import subprocess
import os

def check_python():
    """Check Python version"""
    print("🐍 Checking Python...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Need 3.9+")
        return False

def check_flutter():
    """Check Flutter installation"""
    print("\n🦋 Checking Flutter...")
    try:
        result = subprocess.run(['flutter', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            version_line = result.stdout.split('\n')[0]
            print(f"✅ {version_line}")
            return True
        else:
            print("❌ Flutter command failed")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("❌ Flutter not found - install from https://flutter.dev")
        return False

def check_backend_deps():
    """Check if backend dependencies can be imported"""
    print("\n🔧 Checking Backend Dependencies...")
    
    # Check if we can install basic deps
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'fastapi', 'uvicorn'], 
                      capture_output=True, check=True)
        print("✅ FastAPI and Uvicorn installed")
    except subprocess.CalledProcessError:
        print("❌ Failed to install FastAPI/Uvicorn")
        return False
    
    # Test imports
    try:
        import fastapi
        import uvicorn
        print("✅ Backend dependencies available")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_backend_start():
    """Test if backend can start"""
    print("\n🚀 Testing Backend Startup...")
    
    # Change to backend directory
    backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
    if not os.path.exists(backend_dir):
        print("❌ Backend directory not found")
        return False
    
    # Test if main_simple.py exists
    main_file = os.path.join(backend_dir, 'app', 'main_simple.py')
    if not os.path.exists(main_file):
        print("❌ main_simple.py not found")
        return False
    
    print("✅ Backend files found")
    print("💡 To start backend: cd backend && python3 -m app.main_simple")
    return True

def test_frontend_setup():
    """Test Flutter frontend setup"""
    print("\n📱 Testing Frontend Setup...")
    
    frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
    if not os.path.exists(frontend_dir):
        print("❌ Frontend directory not found")
        return False
    
    pubspec_file = os.path.join(frontend_dir, 'pubspec-simple.yaml')
    if not os.path.exists(pubspec_file):
        print("❌ pubspec-simple.yaml not found")
        return False
    
    print("✅ Frontend files found")
    print("💡 To start frontend: cd frontend && cp pubspec-simple.yaml pubspec.yaml && flutter pub get && flutter run")
    return True

def main():
    """Run all checks"""
    print("🔍 SwasthAI Local Setup Verification")
    print("=" * 40)
    
    checks = [
        check_python(),
        check_flutter(),
        check_backend_deps(),
        test_backend_start(),
        test_frontend_setup()
    ]
    
    print("\n" + "=" * 40)
    if all(checks):
        print("🎉 All checks passed! You're ready to run SwasthAI locally.")
        print("\n📋 Quick Start Commands:")
        print("1. chmod +x start_local.sh && ./start_local.sh")
        print("   OR")
        print("2. Follow manual steps in QUICK_START.md")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        print("📖 See QUICK_START.md for detailed instructions.")

if __name__ == "__main__":
    main()
