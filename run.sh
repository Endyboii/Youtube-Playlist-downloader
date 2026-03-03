#!/bin/bash
# YouTube Playlist Downloader - Linux/Mac Shell Script
# This script helps run the downloader easily on Unix-like systems
# Usage: ./run.sh [command] or ./run.sh --gui

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3 from https://www.python.org/ or using your package manager"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies if not already installed
if ! python3 -c "import yt_dlp" 2>/dev/null; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Check if --gui flag is present
if [ "$1" == "--gui" ] || [ "$1" == "-g" ]; then
    echo "Launching GUI..."
    python3 gui_launcher.py
else
    # Run the application with CLI arguments
    python3 main.py "$@"
fi
