@echo off
title CipherBreaker
cd /d "%~dp0"

:: ── Create virtual environment if it doesn't exist ──────────────────────────
if not exist "venv\Scripts\activate.bat" (
    echo [*] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [!] Python not found. Please install Python 3 and try again.
        pause
        exit /b 1
    )
)

:: ── Activate and install dependencies ───────────────────────────────────────
call venv\Scripts\activate.bat
echo [*] Checking dependencies...
pip install -r requirements.txt --quiet

:: ── Open browser after a short delay (runs in parallel) ─────────────────────
echo [*] Starting server at http://127.0.0.1:5000
start "" /b cmd /c "timeout /t 2 /nobreak >nul && start http://127.0.0.1:5000"

:: ── Start Flask (keeps window open, Ctrl+C to stop) ────────────────────────
python app.py

pause
