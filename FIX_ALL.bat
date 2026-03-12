@echo off
echo ========================================
echo   SmartFlow AI - Complete Fix
echo ========================================
echo.
echo This will fix both frontend and backend issues.
echo.
pause

cd /d "%~dp0"

echo.
echo [1/4] Fixing Backend (NumPy compatibility)...
pip uninstall -y numpy opencv-python
pip install "numpy<2.0.0" opencv-python==4.9.0.80
echo.

echo [2/4] Testing Backend...
python -c "import cv2; print('Backend OK!')"
echo.

echo [3/4] Fixing Frontend (esbuild)...
cd smartflow-dashboard
if exist node_modules rmdir /s /q node_modules
if exist package-lock.json del package-lock.json
call npm install
cd ..
echo.

echo [4/4] All Fixed!
echo.
echo ========================================
echo   Ready to Run!
echo ========================================
echo.
echo Now run: START_DEMO.bat
echo.
pause
