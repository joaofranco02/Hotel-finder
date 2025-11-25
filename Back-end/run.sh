#!/bin/bash
# Script to run the FastAPI development server

echo "🚀 Starting Hotel Finder API..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "⚠️  Virtual environment not found. Creating..."
    python -m venv venv
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/Scripts/activate 2>/dev/null || source venv/bin/activate

# Install dependencies if needed
if ! pip show fastapi > /dev/null 2>&1; then
    echo "📥 Installing dependencies..."
    pip install -r requirements.txt
fi

# Create dataset if it doesn't exist
if [ ! -f "dataset/hoteis.xlsx" ]; then
    echo "📊 Creating sample dataset..."
    python create_dataset.py
fi

echo ""
echo "✅ Starting server..."
echo "📝 API Documentation: http://localhost:8000/docs"
echo "📖 ReDoc: http://localhost:8000/redoc"
echo ""

# Run the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
