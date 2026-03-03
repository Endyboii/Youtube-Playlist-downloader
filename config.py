"""
Configuration file for YouTube Playlist Downloader
"""

import os
from pathlib import Path

# Default directories
DEFAULT_OUTPUT_DIR = os.path.join(os.path.expanduser("~"), "Downloads", "YouTube_Playlists")
CONFIG_DIR = Path.home() / ".youtube_downloader"

# Download settings
DEFAULT_VIDEO_QUALITY = "best"  # Options: best, 1080p, 720p, 480p, 360p
DEFAULT_AUDIO_ONLY = False
DEFAULT_FORMAT = "mp4"  # Options: mp4, mkv, webm

# Download timeout (in seconds)
DOWNLOAD_TIMEOUT = 3600

# Maximum retries for failed downloads
MAX_RETRIES = 3

# Enable logging
ENABLE_LOGGING = True
LOG_DIR = CONFIG_DIR / "logs"

# Create config directory if it doesn't exist
CONFIG_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Supported output formats
SUPPORTED_FORMATS = ["mp4", "mkv", "webm", "avi", "mov", "flv"]

# Supported quality levels
SUPPORTED_QUALITIES = ["best", "1080p", "720p", "480p", "360p", "240p"]
