#!/bin/bash
# Quick setup script for Linux/Mac

echo "Reddit-Telegram Popular Posts - Setup Script"
echo "============================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env from example
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created. Please edit it with your API credentials."
else
    echo "⚠️  .env file already exists. Skipping..."
fi

# Create data directory
mkdir -p data
mkdir -p logs

echo ""
echo "============================================="
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit the .env file with your API credentials"
echo "2. Run 'source venv/bin/activate' to activate the virtual environment"
echo "3. Run 'python main.py' to start the bot"
echo ""
