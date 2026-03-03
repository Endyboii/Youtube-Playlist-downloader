@echo off
REM YouTube Playlist Downloader - Windows Batch Script
REM This script helps run the downloader easily on Windows
REM Usage: run.bat [command] or run.bat --gui

setlocal enabledelayedexpansion

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

REM Check if venv exists, if not create it
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if dependencies are installed
pip show yt-dlp >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Check if --gui flag is present
if "%1"=="--gui" (
    echo Launching GUI...
    python gui_launcher.py
) else if "%1"=="-g" (
    echo Launching GUI...
    python gui_launcher.py
) else (
    REM Run the application with CLI arguments
    python main.py %*
)

pause
