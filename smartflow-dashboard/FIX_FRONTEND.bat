@echo off
echo ========================================
echo   SmartFlow AI - Fix Frontend Issues
echo ========================================
echo.

cd /d "%~dp0"
cd smartflow-dashboard

echo Clearing Vite cache...
if exist node_modules\.vite rmdir /s /q node_modules\.vite
echo.

echo Clearing node_modules...
if exist node_modules rmdir /s /q node_modules
echo.

echo Deleting package-lock.json...
if exist package-lock.json del package-lock.json
echo.

echo Reinstalling dependencies...
call npm install
echo.

echo ========================================
echo   Fix Complete!
echo ========================================
echo.
echo Now try running: npm run dev
echo.
pause
