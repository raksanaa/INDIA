@echo off
echo ========================================
echo   SmartFlow AI - Starting System
echo ========================================
echo.

cd /d "%~dp0"

echo [1/2] Starting Python Backend (Flask + YOLO)...
start "SmartFlow Backend" cmd /k "python app.py"
timeout /t 3 /nobreak >nul

echo [2/2] Starting React Frontend Dashboard...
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
echo Press any key to open browser...
pause >nul

start http://localhost:5173

echo.
echo To stop servers, close both terminal windows.
echo.
pause
