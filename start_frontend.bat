@echo off
echo Starting GTU Virtual Assistant Frontend (React)...
echo.

REM Check if node_modules exists
if not exist "frontend\node_modules" (
    echo Installing dependencies...
    cd frontend
    call npm install
    cd ..
)

REM Start Vite dev server
cd frontend
call npm run dev

pause
