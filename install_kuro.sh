#!/bin/bash

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║                                                           ║"
echo "║   🏥 KURO INSTALLATION SCRIPT                             ║"
echo "║   Installing all dependencies on your macOS device       ║"
echo "║                                                           ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    print_error "This script is designed for macOS"
    exit 1
fi

print_success "Running on macOS"
echo ""

# Step 1: Check Python
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📦 STEP 1: Checking Python Installation"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    print_success "Python installed: $PYTHON_VERSION"
else
    print_error "Python 3 not found"
    print_info "Installing Python 3 using Homebrew..."
    
    # Check if Homebrew is installed
    if ! command -v brew &> /dev/null; then
        print_warning "Homebrew not found. Installing Homebrew first..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    fi
    
    brew install python3
    print_success "Python 3 installed"
fi

# Check pip
if command -v pip3 &> /dev/null; then
    print_success "pip3 is available"
else
    print_warning "pip3 not found, installing..."
    python3 -m ensurepip --upgrade
fi

echo ""

# Step 2: Install Backend Dependencies
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📦 STEP 2: Installing Backend Dependencies"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    print_info "Creating Python virtual environment..."
    python3 -m venv venv
    print_success "Virtual environment created"
else
    print_success "Virtual environment already exists"
fi

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
print_info "Upgrading pip..."
pip install --upgrade pip --quiet

# Install dependencies
print_info "Installing Python packages (this may take a few minutes)..."
if [ -f "requirements-simple.txt" ]; then
    pip install -r requirements-simple.txt --quiet
    print_success "Backend dependencies installed from requirements-simple.txt"
elif [ -f "requirements.txt" ]; then
    pip install -r requirements.txt --quiet
    print_success "Backend dependencies installed from requirements.txt"
else
    print_error "No requirements file found"
fi

# Deactivate virtual environment
deactivate

cd ..
echo ""

# Step 3: Check Flutter (Optional)
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📦 STEP 3: Checking Flutter Installation (Optional)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if command -v flutter &> /dev/null; then
    FLUTTER_VERSION=$(flutter --version | head -n 1)
    print_success "Flutter installed: $FLUTTER_VERSION"
    
    print_info "Running Flutter doctor..."
    flutter doctor
    
    # Install Flutter dependencies
    if [ -d "frontend" ]; then
        print_info "Installing Flutter dependencies..."
        cd frontend
        
        # Use simplified pubspec if available
        if [ -f "pubspec-simple.yaml" ]; then
            cp pubspec-simple.yaml pubspec.yaml
            print_info "Using simplified pubspec.yaml"
        fi
        
        flutter pub get
        print_success "Flutter dependencies installed"
        cd ..
    fi
else
    print_warning "Flutter not installed"
    print_info "Flutter is optional. You can use the web interface without it."
    print_info "To install Flutter later, visit: https://flutter.dev/docs/get-started/install/macos"
fi

echo ""

# Step 4: Install Additional Tools (Optional)
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📦 STEP 4: Checking Additional Tools"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Check Git
if command -v git &> /dev/null; then
    GIT_VERSION=$(git --version)
    print_success "Git installed: $GIT_VERSION"
else
    print_warning "Git not found"
    print_info "Installing Git..."
    brew install git
fi

# Check Node.js (useful for some tools)
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    print_success "Node.js installed: $NODE_VERSION"
else
    print_warning "Node.js not found (optional)"
fi

echo ""

# Step 5: Verify Installation
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📦 STEP 5: Verifying Installation"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Test backend
print_info "Testing backend setup..."
cd backend
source venv/bin/activate

# Check if FastAPI is installed
if python3 -c "import fastapi" 2>/dev/null; then
    print_success "FastAPI installed correctly"
else
    print_error "FastAPI not found"
fi

# Check if uvicorn is installed
if python3 -c "import uvicorn" 2>/dev/null; then
    print_success "Uvicorn installed correctly"
else
    print_error "Uvicorn not found"
fi

deactivate
cd ..

echo ""

# Step 6: Create Quick Start Scripts
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📦 STEP 6: Creating Quick Start Scripts"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Make scripts executable
chmod +x run_kuro_complete.py 2>/dev/null
chmod +x kuro_complete_web.py 2>/dev/null
chmod +x start_local.sh 2>/dev/null

print_success "Scripts are now executable"

echo ""

# Installation Summary
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║                                                           ║"
echo "║   ✨ INSTALLATION COMPLETE!                               ║"
echo "║                                                           ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""
echo "📋 Installation Summary:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Check what's installed
if command -v python3 &> /dev/null; then
    echo "✅ Python 3: $(python3 --version)"
else
    echo "❌ Python 3: Not installed"
fi

if [ -d "backend/venv" ]; then
    echo "✅ Backend Virtual Environment: Created"
else
    echo "❌ Backend Virtual Environment: Not created"
fi

if command -v flutter &> /dev/null; then
    echo "✅ Flutter: $(flutter --version | head -n 1)"
else
    echo "⚠️  Flutter: Not installed (optional)"
fi

if command -v git &> /dev/null; then
    echo "✅ Git: $(git --version)"
else
    echo "⚠️  Git: Not installed"
fi

echo ""
echo "🚀 Next Steps:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "To start KURO, run:"
echo "  ${GREEN}python3 run_kuro_complete.py${NC}"
echo ""
echo "Or use the quick start script:"
echo "  ${GREEN}./start_local.sh${NC}"
echo ""
echo "This will start:"
echo "  • Backend API at http://localhost:8000"
echo "  • Web Interface at http://localhost:8080"
echo "  • Interactive API docs at http://localhost:8000/docs"
echo ""
echo "For more information, see:"
echo "  • QUICK_START.md"
echo "  • HOW_TO_RUN_LOCALLY.md"
echo "  • KURO_PROJECT_COMPLETE.md"
echo ""
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║   🎉 Ready to use KURO!                                   ║"
echo "╚═══════════════════════════════════════════════════════════╝"
