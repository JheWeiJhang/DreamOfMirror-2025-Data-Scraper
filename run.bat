@echo off
title Domo News Monitor
echo ==========================================
echo      Domo News Monitor Launcher
echo ==========================================
echo.

echo [1/3] Checking and installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Failed to install dependencies.
    echo Please make sure Python is installed and added to your PATH.
    echo.
    pause
    exit /b
)

echo.
echo [2/3] Starting application...
echo The browser should open automatically.
echo.
echo Press Ctrl+C to stop the server.
echo.

python app.py

pause
