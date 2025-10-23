#!/bin/bash
# Installation script for Instagram Follower Manager

echo "=================================="
echo "Instagram Follower Manager Setup"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ Found Python $PYTHON_VERSION"
echo ""

# Check pip
echo "Checking pip installation..."
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3."
    exit 1
fi
echo "✅ pip3 is installed"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi
echo ""

# Create config file if it doesn't exist
if [ ! -f config.json ]; then
    echo "Creating configuration file..."
    cp examples/config.example.json config.json
    echo "✅ Created config.json from example"
    echo ""
    echo "⚠️  IMPORTANT: Edit config.json with your Instagram credentials:"
    echo "   - Update 'username' with your Instagram username"
    echo "   - Update 'password' with your Instagram password"
    echo ""
else
    echo "ℹ️  config.json already exists, skipping..."
    echo ""
fi

# Create logs directory
if [ ! -d logs ]; then
    mkdir logs
    echo "✅ Created logs directory"
else
    echo "ℹ️  logs directory already exists"
fi
echo ""

echo "=================================="
echo "✅ Setup completed successfully!"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Edit config.json with your Instagram credentials"
echo "2. Run: python3 run.py --help"
echo "3. Try a dry run first: python3 run.py --remove-followers --dry-run"
echo ""
echo "📚 Documentation:"
echo "   - README.md: Complete documentation"
echo "   - docs/QUICKSTART.md: Quick start guide"
echo "   - docs/SECURITY.md: Security best practices"
echo ""
