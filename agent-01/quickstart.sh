#!/bin/bash
# Quick start script for Agent Project

echo "======================================================"
echo "         Agent Project - Quick Start"
echo "======================================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
echo ""
echo "Checking dependencies..."
if ! python -c "import openai" 2>/dev/null; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    echo "✓ Dependencies installed"
else
    echo "✓ Dependencies already installed"
fi

echo ""
echo "======================================================"
echo "Setup complete! Available commands:"
echo "======================================================"
echo ""
echo "  python verify_setup.py    # Verify your setup"
echo "  python main.py            # Run the agent"
echo ""
echo "Don't forget to add your OpenAI API key to .env file!"
echo "Get your key from: https://platform.openai.com/api-keys"
echo ""
echo "Documentation: docs/getting-started.md"
echo "======================================================"
