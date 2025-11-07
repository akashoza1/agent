#!/bin/bash
# Quick setup script for Mini AI Agent Demo

echo "🤖 Mini AI Agent - Setup Script"
echo "================================"
echo ""

# Check Python
echo "Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON=python3
    echo "✓ Found Python 3"
elif command -v python &> /dev/null; then
    PYTHON=python
    echo "✓ Found Python"
else
    echo "❌ Python not found. Please install Python 3.8+ from python.org"
    exit 1
fi

# Show Python version
echo "Python version: $($PYTHON --version)"
echo ""

# Install requirements
echo "Installing required packages..."
$PYTHON -m pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "✓ Packages installed successfully"
else
    echo "❌ Failed to install packages"
    exit 1
fi
echo ""

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ Created .env file"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your OpenAI API key!"
    echo "   Get your key from: https://platform.openai.com/api-keys"
    echo ""
else
    echo "✓ .env file already exists"
    echo ""
fi

# Final instructions
echo "Setup complete! 🎉"
echo ""
echo "Next steps:"
echo "1. Edit .env and add your OpenAI API key"
echo "2. Run the demo: $PYTHON agent_demo.py"
echo ""
echo "For help, see QUICKSTART.md or README.md"
