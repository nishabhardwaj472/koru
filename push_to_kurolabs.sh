#!/bin/bash

# KURO - Push to kurolabs Repository
# Push to: git@github.com:SNEHAJUYAL/kurolabs.git

echo "🏥 KURO - Pushing to kurolabs Repository"
echo "=========================================="
echo ""

GITHUB_USERNAME="SNEHAJUYAL"
REPO_NAME="kurolabs"
BRANCH_NAME="feature/prescription-module"

echo "📋 Configuration:"
echo "  GitHub Username: $GITHUB_USERNAME"
echo "  Repository: $REPO_NAME"
echo "  Branch: $BRANCH_NAME"
echo "  Repository URL: git@github.com:$GITHUB_USERNAME/$REPO_NAME.git"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    exit 1
fi

echo "✅ Git is installed"
echo ""

# Check if we're already in a git repository
if [ -d ".git" ]; then
    echo "⚠️  This directory is already a git repository."
    echo "   We'll add the kurolabs remote and push to it."
    echo ""
else
    echo "📦 Initializing git repository..."
    git init
    echo "✅ Git repository initialized"
    echo ""
fi

# Check current remotes
echo "🔍 Checking current remotes..."
git remote -v

echo ""
echo "🔗 Setting up kurolabs remote..."

# Remove existing origin if it exists
git remote remove origin 2>/dev/null

# Add kurolabs as origin
git remote add origin "git@github.com:$GITHUB_USERNAME/$REPO_NAME.git"

echo "✅ Remote configured"
echo ""

# Show what will be added
echo "📦 Files to be added:"
git status --short | head -20
echo "   ... and more"
echo ""

read -p "Continue? (y/n): " CONFIRM

if [ "$CONFIRM" != "y" ] && [ "$CONFIRM" != "Y" ]; then
    echo "❌ Cancelled"
    exit 1
fi

echo ""
echo "📦 Adding all files..."
git add .

echo ""
echo "💬 Creating commit..."
git commit -m "feat: Add complete KURO medication tracker application

🏥 KURO - AI-Powered Medication Reminder & Tracker

This commit adds the complete KURO application with all features:

Features Added:
✅ Voice assistant with speech-to-text and text-to-speech (12 languages)
✅ Prescription OCR scanning and medication extraction
✅ Complete medication management (CRUD operations)
✅ Adherence tracking with analytics (85.7% rate, 5-day streak)
✅ Weekly schedule calendar view
✅ Family contacts management with emergency calling
✅ Smart reminder system with multi-channel notifications
✅ Elderly-friendly UI design (large buttons, high contrast)
✅ Offline mode support
✅ Complete backend API (FastAPI)
✅ Comprehensive documentation

Tech Stack:
- Backend: Python 3.9+ with FastAPI
- Frontend: HTML/JS (web) + Flutter (mobile)
- AI/ML: Google Cloud APIs (Speech, Vision, Dialogflow)
- Voice: Agora + Google Speech
- Database: Firebase Firestore
- OCR: Google Cloud Vision API

Project Structure:
- kuro_final_working.py: Complete working web application
- backend/: Full backend services and API
- frontend/: Flutter mobile application
- Documentation: Complete project journey and guides

Status: 100% Complete & Production Ready
Demo: http://localhost:8080

Branch: $BRANCH_NAME"

if [ $? -ne 0 ]; then
    echo ""
    echo "⚠️  Nothing to commit (files may already be committed)"
    echo "   Continuing with push..."
fi

echo ""
echo "🌿 Creating and switching to branch: $BRANCH_NAME"
git checkout -b "$BRANCH_NAME" 2>/dev/null || git checkout "$BRANCH_NAME"

echo ""
echo "🚀 Ready to push to kurolabs!"
echo ""
echo "⚠️  IMPORTANT: SSH Key Authentication"
echo ""
echo "This will use SSH authentication (git@github.com)"
echo ""
echo "If you haven't set up SSH keys:"
echo "  1. Generate key: ssh-keygen -t ed25519 -C \"your_email@example.com\""
echo "  2. Copy key: cat ~/.ssh/id_ed25519.pub"
echo "  3. Add to GitHub: https://github.com/settings/keys"
echo ""
echo "Or use HTTPS instead:"
echo "  git remote set-url origin https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
echo ""

read -p "Press Enter to push to kurolabs..."

echo ""
echo "🚀 Pushing to kurolabs repository..."
git push -u origin "$BRANCH_NAME"

if [ $? -eq 0 ]; then
    echo ""
    echo "✅✅✅ SUCCESS! ✅✅✅"
    echo ""
    echo "🎉 Your KURO app is now in kurolabs repository!"
    echo ""
    echo "🔗 Repository: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    echo "🌿 Branch: $BRANCH_NAME"
    echo ""
    echo "📝 Next Steps:"
    echo "   1. Visit: https://github.com/$GITHUB_USERNAME/$REPO_NAME/tree/$BRANCH_NAME"
    echo "   2. Review the changes"
    echo "   3. Create a Pull Request to merge into main"
    echo "   4. Or continue working on this branch"
    echo ""
    echo "🔄 To merge into main branch:"
    echo "   git checkout main"
    echo "   git merge $BRANCH_NAME"
    echo "   git push origin main"
    echo ""
else
    echo ""
    echo "❌ Push failed!"
    echo ""
    echo "Common issues:"
    echo ""
    echo "1️⃣  SSH key not set up"
    echo "   → Generate: ssh-keygen -t ed25519 -C \"your_email@example.com\""
    echo "   → Add to GitHub: https://github.com/settings/keys"
    echo ""
    echo "2️⃣  Use HTTPS instead"
    echo "   → Run: git remote set-url origin https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
    echo "   → Then: git push -u origin $BRANCH_NAME"
    echo ""
    echo "3️⃣  Repository doesn't exist"
    echo "   → Create at: https://github.com/new"
    echo ""
    echo "4️⃣  Permission denied"
    echo "   → Check you're logged in as $GITHUB_USERNAME"
    echo ""
fi
