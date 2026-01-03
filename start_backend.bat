@echo off
echo ========================================
echo   GTU Virtual Assistant - Backend
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first to create the virtual environment.
    echo.
    pause
    exit /b 1
)

echo [1/4] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo      Virtual environment activated successfully!
echo.

echo [2/4] Checking Ollama service...
python -c "import requests; r = requests.get('http://localhost:11434/api/tags', timeout=3); exit(0 if r.status_code == 200 else 1)" 2>nul
if errorlevel 1 (
    echo WARNING: Ollama service is not running!
    echo          Please start Ollama before using the chatbot.
    echo.
    echo          Download from: https://ollama.ai
    echo          Then run: ollama pull phi3:mini
    echo.
) else (
    echo      Ollama service is running!
    echo.
)

echo [3/4] Checking environment configuration...
if exist "backend\.env" (
    echo      Environment file found: backend\.env
) else (
    echo      Using default configuration
)
echo.

echo [4/4] Starting FastAPI backend server...
echo.
echo ========================================
echo   Server Starting...
echo ========================================
echo.
echo The server may take 10-30 seconds to fully initialize.
echo You will see messages about:
echo   - Loading embedding model (all-MiniLM-L6-v2)
echo   - Initializing ChromaDB
echo   - Starting scraping scheduler
echo.
echo When you see "Application startup complete", the server is ready!
echo.
echo Access Points:
echo   - API Documentation: http://localhost:8000/docs
echo   - Health Check:      http://localhost:8000/api/health
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

cd backend
python main.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo   ERROR: Server failed to start
    echo ========================================
    echo.
    echo Troubleshooting steps:
    echo   1. Check if port 8000 is already in use
    echo   2. Verify all dependencies are installed
    echo   3. Run health check: python scripts\health_check.py
    echo   4. Check logs in: backend\logs\app.log
    echo.
)

pause

