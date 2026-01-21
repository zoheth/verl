#!/bin/bash
# Quick setup script for Mac development environment
# This script sets up verl for code navigation and IDE support (no actual training)

set -e

echo "🍎 verl Mac Development Environment Setup"
echo "=========================================="
echo ""

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Found Python $PYTHON_VERSION"

# Check if Python >= 3.10
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 10 ]); then
    echo "❌ Error: Python 3.10 or higher is required"
    echo "   Current version: $PYTHON_VERSION"
    exit 1
fi

echo ""
echo "📦 Step 1: Creating virtual environment..."
if [ -d ".venv" ]; then
    echo "⚠️  Virtual environment already exists at .venv"
    read -p "Do you want to recreate it? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf .venv
        python3 -m venv .venv
    fi
else
    python3 -m venv .venv
fi

echo "✓ Virtual environment created"
echo ""

echo "🔄 Step 2: Activating virtual environment..."
source .venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

echo "⬆️  Step 3: Upgrading pip..."
pip install --upgrade pip -q
echo "✓ pip upgraded"
echo ""

echo "📚 Step 4: Installing Mac-compatible dependencies..."
echo "   (This may take a few minutes...)"
echo ""

# Install package in editable mode without dependencies
echo "   → Installing verl in editable mode..."
pip install -e . --no-deps -q

# Install Mac-compatible requirements
echo "   → Installing core dependencies..."
pip install -r requirements-mac-dev.txt -q

echo "✓ Dependencies installed"
echo ""

echo "🛠️  Step 5: Installing development tools..."
pip install pre-commit -q
pre-commit install
echo "✓ Pre-commit hooks installed"
echo ""

echo "✅ Setup complete!"
echo ""
echo "📝 Next steps:"
echo "   1. Activate the virtual environment:"
echo "      source .venv/bin/activate"
echo ""
echo "   2. Open your IDE (VSCode or PyCharm)"
echo "      VSCode: code ."
echo ""
echo "   3. Select the Python interpreter from .venv"
echo "      VSCode: Cmd+Shift+P → 'Python: Select Interpreter' → .venv"
echo ""
echo "   4. Read the full guide:"
echo "      docs/MAC_DEV_SETUP.md"
echo ""
echo "⚠️  Note: This setup is for development/IDE support only."
echo "   Actual training requires a Linux machine with CUDA GPUs."
echo ""
echo "Happy coding! 🚀"
