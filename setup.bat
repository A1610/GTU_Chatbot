@echo off
REM Setup script for GTU Virtual Assistant
echo ================================================
echo GTU Virtual Assistant - Setup
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

echo Step 1: Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo.
echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Step 3: Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Step 4: Installing backend dependencies...
cd backend
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install backend dependencies
    pause
    exit /b 1
)
cd ..

echo.
echo Step 5: Installing frontend dependencies...
cd frontend
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install frontend dependencies
    pause
    exit /b 1
)
cd ..

echo.
echo Step 6: Creating .env file...
if not exist backend\.env (
    copy backend\.env.example backend\.env
    echo Created backend\.env from template
    echo IMPORTANT: Please download the Phi-3 Mini model using:
    echo   ollama pull phi3:mini
) else (
    echo .env file already exists, skipping...
)

echo.
echo Step 7: Downloading Ollama model (Phi-3 Mini)...
echo This may take a few minutes...
ollama pull phi3:mini
if errorlevel 1 (
    echo WARNING: Failed to pull Ollama model
    echo Please make sure Ollama is installed and running
    echo Download Ollama from: https://ollama.ai
    echo Then run: ollama pull phi3:mini
) else (
    echo Phi-3 Mini model downloaded successfully!
)

echo.
echo Step 8: Running initial web scraping...
echo This will populate the vector database with GTU data...
cd backend
python scripts\initial_scrape.py
if errorlevel 1 (
    echo WARNING: Initial scraping encountered errors
    echo The system will still work with static knowledge base
)
cd ..

echo.
echo ================================================
echo Setup Complete!
echo ================================================
echo.
echo To start the application:
echo 1. Terminal 1: start_backend.bat
echo 2. Terminal 2: start_frontend.bat
echo.
echo Then open your browser to: http://localhost:8501
echo.
pause
