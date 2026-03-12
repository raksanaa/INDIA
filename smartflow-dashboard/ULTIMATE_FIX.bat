@echo off
echo ========================================
echo   ULTIMATE FIX - Frontend esbuild Issue
echo ========================================
echo.
echo This will completely fix the esbuild error.
echo.
pause

cd /d "%~dp0"

echo [1/5] Stopping any running processes...
taskkill /F /IM node.exe 2>nul
timeout /t 2 /nobreak >nul
echo.

echo [2/5] Clearing all caches...
if exist node_modules rmdir /s /q node_modules
if exist package-lock.json del package-lock.json
if exist .vite rmdir /s /q .vite
echo.

echo [3/5] Clearing npm cache...
call npm cache clean --force
echo.

echo [4/5] Installing with fixed esbuild version...
call npm install
echo.

echo [5/5] Verifying installation...
call npm list esbuild
echo.

echo ========================================
echo   Fix Complete!
echo ========================================
echo.
echo Now try: npm run dev
echo.
pause
