@echo off
title StudentHub - Student Management
cd /d "%~dp0"
echo ==========================================
echo       STUDENTHUB - STUDENT MANAGEMENT
echo ==========================================
where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Install Python 3.10 or newer first.
  pause
  exit /b 1
)
if not exist "venv\Scripts\python.exe" (
  echo Creating project environment...
  python -m venv venv
)
echo Installing required packages...
"venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
  echo Package installation failed. Check your internet connection.
  pause
  exit /b 1
)
echo.
echo Starting StudentHub...
echo Open http://127.0.0.1:5001 in your browser.
echo Keep this window open while using the application.
start "" http://127.0.0.1:5001
"venv\Scripts\python.exe" app.py
pause
