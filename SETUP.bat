@echo off
echo ========================================
echo   SmartFlow AI - First Time Setup
echo ========================================
echo.

cd /d "%~dp0"

echo [1/4] Fixing NumPy compatibility...
pip uninstall -y numpy
pip install "numpy<2.0.0"
echo.

echo [2/4] Installing Python Dependencies...
pip install -r requirements.txt
echo.

echo [3/4] Installing Frontend Dependencies...
cd smartflow-dashboard
call npm install
cd ..
echo.

echo [4/4] Setup Complete!
echo.
echo ========================================
echo   Ready to Run!
echo ========================================
echo.
echo To start the demo, run: START_DEMO.bat
echo.
pause
