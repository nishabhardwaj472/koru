#!/bin/bash

# KURO - Push to GitHub Script
# This script helps you push your KURO application to GitHub

echo "🏥 KURO - GitHub Push Script"
echo "=============================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    echo "Visit: https://git-scm.com/downloads"
    exit 1
fi

echo "✅ Git is installed"
echo ""

# Check if already a git repository
if [ ! -d ".git" ]; then
    echo "📦 Initializing git repository..."
    git init
    echo "✅ Git repository initialized"
else
    echo "✅ Git repository already exists"
fi

echo ""
echo "📝 Please provide your GitHub details:"
echo ""

# Get GitHub username
read -p "Enter your GitHub username: " GITHUB_USERNAME

if [ -z "$GITHUB_USERNAME" ]; then
    echo "❌ GitHub username is required"
    exit 1
fi

# Get repository name
read -p "Enter repository name (default: kuro-medication-tracker): " REPO_NAME
REPO_NAME=${REPO_NAME:-kuro-medication-tracker}

echo ""
echo "📋 Summary:"
echo "  GitHub Username: $GITHUB_USERNAME"
echo "  Repository Name: $REPO_NAME"
echo "  Repository URL: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
echo ""

read -p "Is this correct? (y/n): " CONFIRM

if [ "$CONFIRM" != "y" ] && [ "$CONFIRM" != "Y" ]; then
    echo "❌ Cancelled"
    exit 1
fi

echo ""
echo "🔍 Checking git status..."
git status

echo ""
echo "📦 Adding files to git..."
git add .

echo ""
echo "💬 Creating commit..."
git commit -m "Initial commit: Complete KURO medication tracker app

Features:
- Voice assistant with speech-to-text and text-to-speech
- Prescription OCR scanning
- Medication management (CRUD)
- Adherence tracking with analytics
- Weekly schedule calendar
- Family contacts management
- 12 Indian language support
- Elderly-friendly UI
- Complete backend API
- Comprehensive documentation"

echo ""
echo "🔗 Adding remote repository..."
git remote remove origin 2>/dev/null  # Remove if exists
git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

echo ""
echo "🌿 Setting main branch..."
git branch -M main

echo ""
echo "🚀 Pushing to GitHub..."
echo ""
echo "⚠️  You will be prompted for your GitHub credentials:"
echo "   Username: $GITHUB_USERNAME"
echo "   Password: Use your Personal Access Token (not your password)"
echo ""
echo "   To create a token:"
echo "   1. Go to: https://github.com/settings/tokens"
echo "   2. Generate new token (classic)"
echo "   3. Select 'repo' scope"
echo "   4. Copy and paste the token when prompted"
echo ""

read -p "Press Enter to continue..."

git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo ""
    echo "🎉 Your repository is now available at:"
    echo "   https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    echo ""
    echo "📝 Next steps:"
    echo "   1. Visit your repository on GitHub"
    echo "   2. Add a description and topics"
    echo "   3. Enable GitHub Pages (optional)"
    echo "   4. Share with others!"
    echo ""
else
    echo ""
    echo "❌ Push failed. Common issues:"
    echo "   1. Repository doesn't exist on GitHub"
    echo "      → Create it at: https://github.com/new"
    echo "   2. Authentication failed"
    echo "      → Use Personal Access Token, not password"
    echo "   3. Permission denied"
    echo "      → Check repository permissions"
    echo ""
    echo "📚 See 🚀_GITHUB_DEPLOYMENT_GUIDE.md for detailed help"
fi
