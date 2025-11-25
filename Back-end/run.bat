@echo off
REM Script to run the FastAPI development server on Windows

echo 🚀 Starting Hotel Finder API...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo ⚠️  Virtual environment not found. Creating...
    python -m venv venv
)

REM Activate virtual environment
echo 📦 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies if needed
pip show fastapi >nul 2>&1
if errorlevel 1 (
    echo 📥 Installing dependencies...
    pip install -r requirements.txt
)

REM Create dataset if it doesn't exist
if not exist "dataset\hoteis.xlsx" (
    echo 📊 Creating sample dataset...
    python create_dataset.py
)

echo.
echo ✅ Starting server...
echo 📝 API Documentation: http://localhost:8000/docs
echo 📖 ReDoc: http://localhost:8000/redoc
echo.

REM Run the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
