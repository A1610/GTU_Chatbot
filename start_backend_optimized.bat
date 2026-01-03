@echo off
REM Optimized GTU Virtual Assistant Backend Startup Script
REM Uses production-optimized uvicorn settings for best performance

echo ========================================
echo GTU Virtual Assistant - Backend (OPTIMIZED)
echo ========================================
echo.

REM Set environment variables for better performance
set PYTHONUNBUFFERED=1

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if Ollama is running
echo Checking Ollama service...
curl -s http://localhost:11434/api/version >nul 2>&1
if errorlevel 1 (
    echo.
    echo WARNING: Ollama service is not running!
    echo Please start Ollama first:
    echo   - Windows: Start Ollama from Start Menu
    echo   - Or run: ollama serve
    echo.
    pause
)

REM Navigate to backend directory
cd /d "%~dp0\backend"

echo.
echo Starting OPTIMIZED FastAPI backend with uvicorn...
echo Using production settings:
echo   - Workers: 2
echo   - Timeout: 30s keep-alive
echo   - Concurrency limit: 100
echo   - Host: 0.0.0.0
echo   - Port: 8000
echo.

REM Run with optimized uvicorn settings (direct command, no reload for speed)
uvicorn main:app ^
  --host 0.0.0.0 ^
  --port 8000 ^
  --workers 2 ^
  --timeout-keep-alive 30 ^
  --limit-concurrency 100 ^
  --backlog 2048 ^
  --log-level info

REM If server stops
echo.
echo Backend server stopped.
pause
