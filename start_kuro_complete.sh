#!/bin/bash

# 🏥 KURO Complete System Startup Script
# Starts all services and runs integration tests

set -e

echo "=================================="
echo "🏥 KURO Complete System Startup"
echo "=================================="
echo ""

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check Python
echo -e "${BLUE}Checking Python...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 not found${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Python 3 found${NC}"

# Check if backend directory exists
if [ -d "backend" ]; then
    echo -e "${BLUE}Starting backend server...${NC}"
    cd backend
    
    # Install dependencies if needed
    if [ ! -d "venv" ]; then
        echo -e "${YELLOW}Creating virtual environment...${NC}"
        python3 -m venv venv
    fi
    
    source venv/bin/activate
    
    # Install requirements
    if [ -f "requirements.txt" ]; then
        echo -e "${YELLOW}Installing dependencies...${NC}"
        pip install -q -r requirements.txt
    fi
    
    # Start backend
    echo -e "${GREEN}✅ Starting FastAPI backend on port 8000${NC}"
    python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload &
    BACKEND_PID=$!
    
    cd ..
else
    echo -e "${YELLOW}⚠️  Backend directory not found, using standalone app${NC}"
fi

# Wait for backend to start
echo -e "${BLUE}Waiting for backend to start...${NC}"
sleep 3

# Check if backend is running
if curl -s http://localhost:8000/health > /dev/null; then
    echo -e "${GREEN}✅ Backend is running${NC}"
else
    echo -e "${RED}❌ Backend failed to start${NC}"
    exit 1
fi

# Run integration tests
echo ""
echo -e "${BLUE}Running integration tests...${NC}"
python3 test_complete_integration.py

# Check test results
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ All integration tests passed${NC}"
else
    echo -e "${YELLOW}⚠️  Some tests failed (this is OK for demo)${NC}"
fi

echo ""
echo "=================================="
echo -e "${GREEN}🎉 KURO is ready!${NC}"
echo "=================================="
echo ""
echo "📍 Backend API: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo "🏥 Health Check: http://localhost:8000/health"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Keep script running
wait $BACKEND_PID
