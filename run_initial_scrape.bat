@echo off
REM Run initial scraping for GTU Virtual Assistant
echo ========================================
echo GTU Virtual Assistant - Initial Scraping
echo ========================================
echo.

REM Go to GTU-POC2 root directory
cd /d "%~dp0.."

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Set PYTHONPATH to include the project root
set PYTHONPATH=%CD%

REM Run the scraping script
cd backend
python scripts\initial_scrape.py
cd ..

pause
