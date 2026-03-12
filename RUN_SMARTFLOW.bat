@echo off
echo.
echo ========================================
echo   SmartFlow AI - Quick Start
echo ========================================
echo.

cd /d "%~dp0"

echo [Step 1] Checking if traffic.mp4 exists...
if exist traffic.mp4 (
    echo ✓ traffic.mp4 found
) else (
    echo ✗ traffic.mp4 NOT found
    echo.
    echo Please download a traffic video:
    echo 1. Go to: https://www.pexels.com/search/videos/traffic/
    echo 2. Download any traffic video
    echo 3. Save as: traffic.mp4
    echo 4. Put in: %cd%
    echo.
    pause
    exit /b
)

echo.
echo [Step 2] Starting Backend...
start "SmartFlow Backend" cmd /k "python app.py"
timeout /t 3 /nobreak >nul

echo [Step 3] Starting Frontend...
cd smartflow-dashboard
start "SmartFlow Frontend" cmd /k "npm run dev"

echo.
echo ========================================
echo   System Starting...
echo ========================================
echo.
echo Backend: http://localhost:5000
echo Frontend: http://localhost:5173
echo.
echo Waiting for servers to start...
timeout /t 5 /nobreak >nul

echo.
echo Opening browser...
start http://localhost:5173

echo.
echo ========================================
echo   SmartFlow AI is Running!
echo ========================================
echo.
echo Dashboard: http://localhost:5173
echo.
echo To stop: Close both terminal windows
echo.
pause
