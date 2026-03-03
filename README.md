# 🎵 YouTube Playlist Downloader

A stylized, feature-rich tool for downloading YouTube playlists, channels, and single videos with both GUI and CLI interfaces.

## Features

✨ **Stylized GUI Interface** - Modern PyQt6 interface with dark theme
🖥️ **Powerful CLI** - Command-line interface with rich formatting
🎬 **Playlist Downloads** - Download entire playlists
📺 **Channel Downloads** - Download all videos from a channel
🎥 **Single Video Download** - Download individual videos
🎵 **Audio Extraction** - Convert videos to MP3 automatically
📊 **Quality Options** - Choose video quality (1080p, 720p, 480p, etc.)
📋 **Format Support** - Multiple output formats (MP4, MKV, WebM, etc.)
📝 **Subtitle Download** - Download subtitles along with videos
⚡ **Fast Downloads** - Parallel downloading with progress tracking
🔄 **Resume Support** - Automatically resume interrupted downloads
🛡️ **Error Handling** - Robust error handling with helpful messages

## Requirements

- Python 3.8+
- FFmpeg (required for audio conversion)
- yt-dlp (YouTube downloading library)
- PyQt6 (for GUI interface)

### Install FFmpeg

**Windows (using Chocolatey):**
```powershell
choco install ffmpeg
```

**Windows (manual):**
1. Download from https://ffmpeg.org/download.html
2. Add FFmpeg to your system PATH

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install ffmpeg
```

## Installation

1. Clone or extract the YouTube Playlist Downloader
```bash
cd Youtube-Playlist-downloader
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### GUI Mode (Recommended for beginners)

Launch the GUI application:

**Windows:**
```bash
run.bat --gui
```

**Mac/Linux:**
```bash
./run.sh --gui
```

Or directly:
```bash
python gui_launcher.py
```

The GUI provides an intuitive interface for:
- Selecting playlists, channels, or videos
- Setting quality, format, and output directory
- Viewing real-time download progress
- Managing download history and logs

### CLI Mode

#### Download a Playlist
```bash
python main.py download "https://www.youtube.com/playlist?list=PLxxxxxxxxxxxxxx"
```

#### Download a Channel
```bash
python main.py download "https://www.youtube.com/@channelname"
```

#### Download a Single Video
```bash
python main.py download "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

#### Download with Audio Only (MP3)
```bash
python main.py download "URL" --audio-only
```

#### Specify Quality
```bash
python main.py download "URL" --quality 720p
```

#### Specify Format
```bash
python main.py download "URL" --format mkv
```

#### Custom Output Directory
```bash
python main.py download "URL" --output "my_videos"
```

#### Get Content Information
```bash
python main.py info "URL"
```

### Command Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--output` | `-o` | Output directory | `downloads` |
| `--audio-only` | `-a` | Download audio only (MP3) | `False` |
| `--quality` | `-q` | Video quality | `best` |
| `--format` | `-f` | Output format | `mp4` |
| `--type` | `-t` | Content type (playlist/channel/video) | `auto` |

### Available Quality Levels
- `best` - Highest available quality
- `1080p` - Full HD
- `720p` - HD
- `480p` - Standard
- `360p` - Low
- `240p` - Very Low

### Supported Formats
- `mp4` - Most compatible
- `mkv` - Best quality preservation
- `webm` - Web format
- `avi` - Legacy format
- `mov` - Apple format
- `flv` - Flash video

## Examples

### Using the GUI
1. Run `run.bat --gui` (Windows) or `./run.sh --gui` (Mac/Linux)
2. Paste your YouTube URL
3. Select content type (Playlist/Channel/Video)
4. Choose quality, format, and output directory
5. Click "Download" and monitor progress

### CLI Examples

```bash
# Basic playlist download
python main.py download "https://www.youtube.com/playlist?list=PLxxxxxxxxxxxxxx"

# Download channel as MP3
python main.py download "https://www.youtube.com/@channelname" -a

# High-quality video download
python main.py download "https://www.youtube.com/watch?v=xxxxx" -q 1080p -f mkv

# Get playlist info first
python main.py info "https://www.youtube.com/playlist?list=PLxxxxxxxxxxxxxx"

# Complete command with all options
python main.py download "URL" \
  --output "videos" \
  --quality 720p \
  --format mp4 \
  --audio-only
```

## Project Structure

```
Youtube-Playlist-downloader/
├── gui.py                 # GUI application (PyQt6)
├── gui_launcher.py        # GUI entry point
├── main.py               # CLI application
├── downloader.py         # Core downloading logic
├── config.py            # Configuration settings
├── examples.py          # Usage examples
├── requirements.txt     # Python dependencies
├── run.bat             # Windows launcher
├── run.sh              # Mac/Linux launcher
├── README.md           # This file
└── QUICKSTART.md       # Quick start guide
```

## Troubleshooting

### "FFmpeg not found"
- Ensure FFmpeg is installed and added to your system PATH
- Test installation: `ffmpeg -version`

### "yt-dlp failed to extract"
- YouTube may have changed their site structure
- Update yt-dlp: `pip install --upgrade yt-dlp`

### GUI won't start
- Install PyQt6: `pip install PyQt6`
- Ensure all dependencies are installed: `pip install -r requirements.txt`

### Downloads stop midway
- Check your internet connection
- Try again - downloads will resume from where they stopped
- Check available disk space

### Permission denied error
- Ensure output directory has write permissions
- Try using a different output directory

### "This content is not available"
- Content URL may be incorrect
- Content might be private or removed
- Use the `info` command to verify first

## Performance Tips

1. **Quality Selection**: Lower quality downloads faster
2. **Audio Only**: Much faster than video downloads
3. **Format Choice**: MP4 is fastest
4. **Network**: Use a stable, fast internet connection

## Advanced Configuration

Edit `config.py` to customize:
- Default output directory
- Default video quality
- Download timeout
- Maximum retry attempts
- Logging settings

## Development

Install development dependencies:
```bash
pip install -r requirements-dev.txt
```

## License

Feel free to use and modify this tool for your needs.

## Disclaimer

This tool is for personal use only. Please respect copyright and YouTube's Terms of Service when downloading content. Only download content you have permission to download.

---

Need help? See [QUICKSTART.md](QUICKSTART.md) for a quick setup guide.
