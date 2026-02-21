#!/usr/bin/env bash
# ============================================================
#  Smart Expense Tracker - Setup & Run Script
#  Usage: bash run.sh
# ============================================================

set -e

echo ""
echo "╔══════════════════════════════════════╗"
echo "║   💳 Smart Expense Tracker Setup     ║"
echo "╚══════════════════════════════════════╝"
echo ""

# Navigate to project root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check Python
if ! command -v python3 &>/dev/null; then
    echo "❌ Python 3 is required. Please install it from https://python.org"
    exit 1
fi
echo "✅ Python: $(python3 --version)"

# Create virtual environment
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate venv
source .venv/bin/activate
echo "✅ Virtual environment activated"

# Install dependencies
echo "📦 Installing dependencies..."
pip install -q -r requirements.txt
echo "✅ Dependencies installed"

# Run the app
echo ""
echo "🚀 Starting Smart Expense Tracker..."
echo "   URL: http://localhost:5000"
echo "   Demo: username=demo, password=demo123"
echo "   Press Ctrl+C to stop"
echo ""

cd backend
python app.py
