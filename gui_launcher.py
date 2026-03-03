#!/usr/bin/env python3
"""
YouTube Downloader GUI Launcher
Simple script to launch the GUI application
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    try:
        from gui import main
        main()
    except ImportError as e:
        print("Error: GUI dependencies not installed!")
        print("Run: pip install -r requirements.txt")
        print(f"Missing module: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting GUI: {e}")
        sys.exit(1)
