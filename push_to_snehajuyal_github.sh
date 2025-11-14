#!/bin/bash

# KURO - Push to SNEHAJUYAL's GitHub
# Customized script for GitHub user: SNEHAJUYAL

echo "🏥 KURO - Pushing to SNEHAJUYAL's GitHub"
echo "=========================================="
echo ""

GITHUB_USERNAME="SNEHAJUYAL"
REPO_NAME="kuro-medication-tracker"

echo "📋 Configuration:"
echo "  GitHub Username: $GITHUB_USERNAME"
echo "  Repository Name: $REPO_NAME"
echo "  Repository URL: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    exit 1
fi

echo "✅ Git is installed"
echo ""

# Initialize git if needed
if [ ! -d ".git" ]; then
    echo "📦 Initializing git repository..."
    git init
    echo "✅ Git repository initialized"
else
    echo "✅ Git repository already exists"
fi

echo ""
echo "📦 Adding files to git..."
git add .

echo ""
echo "💬 Creating commit..."
git commit -m "Initial commit: Complete KURO medication tracker app

🏥 KURO - AI-Powered Medication Reminder & Tracker

Features:
✅ Voice assistant with speech-to-text and text-to-speech
✅ Prescription OCR scanning
✅ Medication management (CRUD)
✅ Adherence tracking with analytics (85.7% rate, 5-day streak)
✅ Weekly schedule calendar
✅ Family contacts management
✅ 12 Indian language support
✅ Elderly-friendly UI design
✅ Complete backend API (FastAPI)
✅ Comprehensive documentation

Tech Stack:
- Backend: Python + FastAPI
- Frontend: HTML/JS + Flutter
- AI/ML: Google Cloud APIs + Dialogflow
- Voice: Agora + Google Speech
- Database: Firebase Firestore

Status: 100% Complete & Working
Demo: http://localhost:8080"

echo ""
echo "🔗 Adding remote repository..."
git remote remove origin 2>/dev/null
git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

echo ""
echo "🌿 Setting main branch..."
git branch -M main

echo ""
echo "🚀 Ready to push to GitHub!"
echo ""
echo "⚠️  IMPORTANT: Authentication Required"
echo ""
echo "You will be prompted for credentials:"
echo "  Username: $GITHUB_USERNAME"
echo "  Password: Use your Personal Access Token (NOT your password)"
echo ""
echo "📝 To create a Personal Access Token:"
echo "  1. Go to: https://github.com/settings/tokens"
echo "  2. Click 'Generate new token (classic)'"
echo "  3. Name it: 'KURO App'"
echo "  4. Select scope: 'repo' (check the box)"
echo "  5. Click 'Generate token'"
echo "  6. Copy the token (you won't see it again!)"
echo "  7. Paste it when prompted for password"
echo ""

read -p "Press Enter when you're ready to push..."

echo ""
echo "🚀 Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅✅✅ SUCCESS! ✅✅✅"
    echo ""
    echo "🎉 Your KURO app is now on GitHub!"
    echo ""
    echo "🔗 Repository URL:"
    echo "   https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    echo ""
    echo "📝 Next Steps:"
    echo "   1. Visit: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    echo "   2. Add repository description"
    echo "   3. Add topics: medication-tracker, elderly-care, voice-assistant, healthcare, python, fastapi, ai, india"
    echo "   4. Update README.md with your info"
    echo "   5. Share with others!"
    echo ""
    echo "🌟 Don't forget to star your own repo!"
    echo ""
else
    echo ""
    echo "❌ Push failed!"
    echo ""
    echo "Common issues:"
    echo ""
    echo "1️⃣  Repository doesn't exist yet"
    echo "   → Create it at: https://github.com/new"
    echo "   → Name: $REPO_NAME"
    echo "   → Don't initialize with README"
    echo ""
    echo "2️⃣  Authentication failed"
    echo "   → Use Personal Access Token, NOT password"
    echo "   → Get token: https://github.com/settings/tokens"
    echo ""
    echo "3️⃣  Permission denied"
    echo "   → Make sure you're logged in as $GITHUB_USERNAME"
    echo ""
    echo "📚 For detailed help, see: 🚀_GITHUB_DEPLOYMENT_GUIDE.md"
    echo ""
fi
