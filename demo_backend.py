#!/usr/bin/env python3
"""
Standalone SwasthAI Backend Demo
Run this file directly to see the API in action without any dependencies.
"""

import json
import http.server
import socketserver
from urllib.parse import urlparse, parse_qs
import threading
import webbrowser
import time

# Mock data
USERS = {
    "user_123": {
        "id": "user_123",
        "name": "Ramesh Kumar",
        "email": "ramesh@example.com",
        "language": "hi",
        "high_contrast_mode": True,
        "font_size": 22.0
    }
}

MEDICATIONS = {
    "med_1": {
        "id": "med_1",
        "user_id": "user_123",
        "name": "Metformin",
        "dosage": "500mg",
        "frequency": "twice daily",
        "instructions": "Take with meals",
        "is_active": True,
        "confidence": 0.95
    },
    "med_2": {
        "id": "med_2", 
        "user_id": "user_123",
        "name": "Lisinopril",
        "dosage": "10mg",
        "frequency": "once daily",
        "instructions": "Take in the morning",
        "is_active": True,
        "confidence": 0.98
    }
}

class SwasthAIHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Set CORS headers
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        # Route handling
        if path == '/':
            response = {
                "message": "🏥 SwasthAI API Demo is running!",
                "version": "1.0.0-demo",
                "status": "healthy",
                "endpoints": [
                    "GET / - This welcome message",
                    "GET /health - Health check",
                    "GET /api/v1/users - List all users",
                    "GET /api/v1/users/{user_id} - Get specific user",
                    "GET /api/v1/medications/{user_id} - Get user medications",
                    "GET /api/v1/adherence/{user_id} - Get adherence report",
                    "POST /api/v1/voice/query - Process voice query (use POST)",
                    "POST /api/v1/prescriptions/upload - Upload prescription (use POST)"
                ]
            }
        elif path == '/health':
            response = {
                "status": "healthy",
                "environment": "demo",
                "version": "1.0.0-demo",
                "timestamp": time.time()
            }
        elif path == '/api/v1/users':
            response = {
                "status": "success",
                "users": list(USERS.values())
            }
        elif path.startswith('/api/v1/users/'):
            user_id = path.split('/')[-1]
            if user_id in USERS:
                response = {
                    "status": "success",
                    "user": USERS[user_id]
                }
            else:
                response = {
                    "status": "error",
                    "message": "User not found"
                }
        elif path.startswith('/api/v1/medications/'):
            user_id = path.split('/')[-1]
            user_medications = [med for med in MEDICATIONS.values() 
                              if med["user_id"] == user_id]
            response = {
                "status": "success",
                "medications": user_medications,
                "count": len(user_medications)
            }
        elif path.startswith('/api/v1/adherence/'):
            user_id = path.split('/')[-1]
            response = {
                "status": "success",
                "adherence_report": {
                    "user_id": user_id,
                    "period": "week",
                    "overall_adherence": 85.7,
                    "medications": [
                        {
                            "medication_id": "med_1",
                            "name": "Metformin",
                            "scheduled_doses": 14,
                            "taken_doses": 12,
                            "missed_doses": 2,
                            "adherence_percentage": 85.7
                        }
                    ]
                }
            }
        else:
            response = {
                "status": "error",
                "message": "Endpoint not found",
                "available_endpoints": [
                    "/",
                    "/health", 
                    "/api/v1/users",
                    "/api/v1/users/{user_id}",
                    "/api/v1/medications/{user_id}",
                    "/api/v1/adherence/{user_id}"
                ]
            }
        
        self.wfile.write(json.dumps(response, indent=2).encode())
    
    def do_POST(self):
        """Handle POST requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Read request body
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        # Set CORS headers
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        if path == '/api/v1/voice/query':
            try:
                data = json.loads(post_data.decode()) if post_data else {}
                query_text = data.get('text', 'Hello')
                
                response = {
                    "status": "success",
                    "query_result": {
                        "recognized_text": query_text,
                        "intent": "medication.query" if "medication" in query_text.lower() else "greeting",
                        "response": f"I heard you say: '{query_text}'. How can I help you with your medications?",
                        "audio_response": "mock_audio_data"
                    }
                }
            except:
                response = {
                    "status": "error",
                    "message": "Invalid JSON in request body"
                }
                
        elif path == '/api/v1/prescriptions/upload':
            response = {
                "status": "success",
                "medications": [
                    {
                        "name": "Metformin",
                        "dosage": "500mg",
                        "frequency": "twice daily",
                        "duration": "30 days",
                        "instructions": "Take with meals",
                        "confidence": 0.95
                    }
                ],
                "processing_time": 2.3,
                "user_id": "user_123"
            }
        else:
            response = {
                "status": "error",
                "message": "POST endpoint not found"
            }
        
        self.wfile.write(json.dumps(response, indent=2).encode())
    
    def do_OPTIONS(self):
        """Handle OPTIONS requests for CORS"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)
    print("🌐 Opening browser...")
    webbrowser.open('http://localhost:8000')

def main():
    PORT = 8000
    
    print("🏥 SwasthAI Backend Demo")
    print("=" * 30)
    print(f"🚀 Starting server on port {PORT}...")
    
    try:
        with socketserver.TCPServer(("", PORT), SwasthAIHandler) as httpd:
            print(f"✅ Server running at: http://localhost:{PORT}")
            print(f"📖 API Documentation: http://localhost:{PORT}")
            print(f"❤️  Health Check: http://localhost:{PORT}/health")
            print(f"👥 Users: http://localhost:{PORT}/api/v1/users")
            print(f"💊 Medications: http://localhost:{PORT}/api/v1/medications/user_123")
            print("")
            print("🔧 Test with curl:")
            print(f"   curl http://localhost:{PORT}/health")
            print(f"   curl http://localhost:{PORT}/api/v1/users")
            print("")
            print("Press Ctrl+C to stop the server")
            
            # Open browser in background
            browser_thread = threading.Thread(target=open_browser)
            browser_thread.daemon = True
            browser_thread.start()
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ Port {PORT} is already in use")
            print("💡 Try: lsof -ti:8000 | xargs kill -9")
        else:
            print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    main()
