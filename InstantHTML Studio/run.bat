@echo off
REM HTML Quick-Styler Startup Script

echo ============================================
echo HTML Quick-Styler - AI Web Page Generator
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo Installing dependencies...
pip install -q -r requirements.txt

if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

REM Check if .env exists
if not exist ".env" (
    echo.
    echo Note: .env file not found. Creating from example...
    copy .env.example .env
    echo Please edit .env with your API credentials
)

REM Launch the application
echo.
echo Launching HTML Quick-Styler...
echo Open your browser to http://localhost:7860
echo Press Ctrl+C to stop the application
echo.

python src\app.py

pause
