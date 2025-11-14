#!/usr/bin/env python3
"""
KURO Complete System Launcher
Runs the entire KURO Medication Reminder System with all features
"""

import subprocess
import sys
import time
import webbrowser
import threading
from pathlib import Path

def print_banner():
    """Print KURO banner"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   🏥 KURO MEDICATION REMINDER SYSTEM                      ║
║   Complete Application Launcher                          ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)

def check_prerequisites():
    """Check if required software is installed"""
    print("🔍 Checking prerequisites...")
    
    # Check Python
    try:
        result = subprocess.run(['python3', '--version'], 
                              capture_output=True, text=True)
        print(f"✅ Python: {result.stdout.strip()}")
    except:
        print("❌ Python 3 not found")
        return False
    
    # Check if backend exists
    if not Path('backend').exists():
        print("❌ Backend directory not found")
        return False
    
    print("✅ Backend files found")
    
    # Check Flutter (optional)
    try:
        result = subprocess.run(['flutter', '--version'], 
                              capture_output=True, text=True, timeout=5)
        print("✅ Flutter installed")
        return True
    except:
        print("⚠️  Flutter not installed (will use web interface)")
        return True

def install_backend_dependencies():
    """Install backend dependencies"""
    print("\n📦 Installing backend dependencies...")
    
    try:
        # Create venv if it doesn't exist
        venv_path = Path('backend/venv')
        if not venv_path.exists():
            print("Creating virtual environment...")
            subprocess.run(['python3', '-m', 'venv', 'backend/venv'], 
                         check=True)
        
        # Install dependencies
        print("Installing Python packages...")
        pip_cmd = 'backend/venv/bin/pip' if sys.platform != 'win32' else 'backend\\venv\\Scripts\\pip'
        
        subprocess.run([pip_cmd, 'install', '-q', '-r', 
                       'backend/requirements-simple.txt'], 
                      check=True)
        
        print("✅ Backend dependencies installed")
        return True
    except Exception as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def start_backend():
    """Start the backend server"""
    print("\n🚀 Starting KURO Backend Server...")
    
    try:
        # Use system python3 instead of venv
        python_cmd = 'python3'
        
        # Start backend process
        process = subprocess.Popen(
            [python_cmd, '-m', 'app.main_simple'],
            cwd='backend',
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait for backend to start
        print("⏳ Waiting for backend to start...")
        time.sleep(5)
        
        # Check if backend is running
        import urllib.request
        try:
            urllib.request.urlopen('http://localhost:8000/health', timeout=5)
            print("✅ Backend server running at http://localhost:8000")
            print("📚 API Documentation: http://localhost:8000/docs")
            return process
        except:
            print("❌ Backend failed to start")
            return None
            
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return None

def start_web_interface():
    """Start the web interface"""
    print("\n🌐 Starting KURO Web Interface...")
    
    try:
        process = subprocess.Popen(
            ['python3', 'kuro_complete_web.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        time.sleep(2)
        print("✅ Web interface running at http://localhost:8080")
        
        # Open browser
        def open_browser():
            time.sleep(1)
            webbrowser.open('http://localhost:8080')
        
        threading.Thread(target=open_browser, daemon=True).start()
        
        return process
    except Exception as e:
        print(f"❌ Error starting web interface: {e}")
        return None

def show_features():
    """Show available features"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║  🎯 KURO FEATURES AVAILABLE                               ║
╠═══════════════════════════════════════════════════════════╣
║                                                           ║
║  ✅ Medication Management                                 ║
║     • Add, view, edit medications                        ║
║     • Prescription scanning (OCR)                        ║
║     • Dosage tracking                                    ║
║                                                           ║
║  ✅ Voice Interface                                       ║
║     • Voice commands                                     ║
║     • Speech-to-text                                     ║
║     • Text-to-speech responses                           ║
║     • 12+ languages supported                            ║
║                                                           ║
║  ✅ Smart Reminders                                       ║
║     • Scheduled notifications                            ║
║     • Recurring reminders                                ║
║     • Missed dose alerts                                 ║
║                                                           ║
║  ✅ Adherence Tracking                                    ║
║     • Daily/weekly/monthly reports                       ║
║     • Compliance percentage                              ║
║     • Trend analysis                                     ║
║                                                           ║
║  ✅ Family Notifications                                  ║
║     • Emergency alerts                                   ║
║     • Missed medication notifications                    ║
║     • Adherence reports                                  ║
║                                                           ║
║  ✅ Elderly-Friendly UI                                   ║
║     • Large fonts & buttons                              ║
║     • High contrast colors                               ║
║     • Simple navigation                                  ║
║     • Voice-first design                                 ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)

def show_usage_instructions():
    """Show how to use the system"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║  📖 HOW TO USE KURO                                       ║
╠═══════════════════════════════════════════════════════════╣
║                                                           ║
║  1️⃣  WEB INTERFACE (http://localhost:8080)               ║
║     • Click buttons to interact                          ║
║     • Test voice commands                                ║
║     • View medications                                   ║
║     • Mark doses as taken                                ║
║                                                           ║
║  2️⃣  API TESTING (http://localhost:8000/docs)            ║
║     • Interactive API documentation                      ║
║     • Test all endpoints                                 ║
║     • View request/response formats                      ║
║                                                           ║
║  3️⃣  DEMO SCRIPTS                                        ║
║     • python3 test_speech_demo.py                        ║
║     • python3 test_chatbot_demo.py                       ║
║     • python3 test_voice_interaction_demo.py             ║
║     • python3 test_task4_demo.py                         ║
║                                                           ║
║  4️⃣  MOBILE APP (if Flutter installed)                   ║
║     • cd frontend                                        ║
║     • flutter run                                        ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)

def main():
    """Main launcher function"""
    print_banner()
    
    # Check prerequisites
    if not check_prerequisites():
        print("\n❌ Prerequisites check failed")
        print("💡 Please install required software and try again")
        return
    
    # Install dependencies
    if not install_backend_dependencies():
        print("\n❌ Failed to install dependencies")
        return
    
    # Start backend
    backend_process = start_backend()
    if not backend_process:
        print("\n❌ Failed to start backend")
        return
    
    # Start web interface
    web_process = start_web_interface()
    
    # Show features and instructions
    show_features()
    show_usage_instructions()
    
    print("""
╔═══════════════════════════════════════════════════════════╗
║  ✨ KURO IS NOW RUNNING!                                  ║
╠═══════════════════════════════════════════════════════════╣
║                                                           ║
║  🌐 Web Interface: http://localhost:8080                  ║
║  📚 API Docs: http://localhost:8000/docs                  ║
║  ❤️  Health Check: http://localhost:8000/health           ║
║                                                           ║
║  Press Ctrl+C to stop all services                       ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)
    
    try:
        # Keep running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down KURO...")
        
        # Stop processes
        if backend_process:
            backend_process.terminate()
            print("✅ Backend stopped")
        
        if web_process:
            web_process.terminate()
            print("✅ Web interface stopped")
        
        print("\n👋 KURO stopped successfully. Thank you!")

if __name__ == "__main__":
    main()
