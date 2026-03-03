# Quick Start Guide

## ⚡ 5-Minute Setup

### Windows Users

1. **Install FFmpeg** (If you don't have it)
   - Download from: https://ffmpeg.org/download.html
   - Or use Chocolatey: `choco install ffmpeg`

2. **Run the Setup Script**
   ```cmd
   run.bat --gui
   ```
   
   The first time you run it, it will:
   - Create a Python virtual environment
   - Install all re quired dependencies
   - Launch the GUI application

3. **Download Your Content**
   - Paste a YouTube URL (playlist, channel, or video)
   - Select content type (auto-detected)
   - Choose quality and format
   - Click "Download"

### Linux/Mac Users

1. **Install FFmpeg** (If you don't have it)
   ```bash
   # Mac
   brew install ffmpeg
   
   # Ubuntu/Debian
   sudo apt-get install ffmpeg
   
   # Fedora
   sudo dnf install ffmpeg
   ```

2. **Make the Script Executable**
   ```bash
   chmod +x run.sh
   ```

3. **Run the Setup Script**
   ```bash
   ./run.sh --gui
   ```

4. **Download Your Content**
   - Paste a YouTube URL (playlist, channel, or video)
   - Select content type (auto-detected)
   - Choose quality and format
   - Click "Download"

## 🎯 GUI vs CLI

### GUI Mode (Recommended for Most Users)

**Windows:**
```bash
run.bat --gui
```

**Mac/Linux:**
```bash
./run.sh --gui
```

**Advantages:**
- ✅ Easy to use interface
- ✅ Real-time progress tracking
- ✅ Visual feedback
- ✅ No command-line knowledge needed

### CLI Mode (For Advanced Users)

**Windows:**
```bash
run.bat download "URL"
```

**Mac/Linux:**
```bash
./run.sh download "URL"
```

**Advantages:**
- ✅ Scriptable
- ✅ Automation friendly
- ✅ Lightweight
- ✅ Works over SSH

## 🎬 Supported Content Types

### Playlists
```
URL: https://www.youtube.com/playlist?list=PLxxxxxx
Downloads: All videos in the playlist
```

### Channels
```
URL: https://www.youtube.com/@channelname
URL: https://www.youtube.com/c/channelname
Downloads: All videos from the channel
```

### Single Videos
```
URL: https://www.youtube.com/watch?v=xxxxx
Downloads: Just that one video
```

## 📋 Common Tasks

### Download a Playlist
1. Copy playlist URL: `https://www.youtube.com/playlist?list=...`
2. Paste in GUI
3. Select "Playlist"
4. Click "Download"

### Download a Channel
1. Copy channel URL: `https://www.youtube.com/@channelname`
2. Paste in GUI
3. Select "Channel"
4. Click "Download"

### Download a Single Video
1. Copy video URL: `https://www.youtube.com/watch?v=...`
2. Paste in GUI
3. Select "Single Video"
4. Click "Download"

### Download as MP3 Only
1. Paste URL
2. Check "Download Audio Only (MP3)"
3. Click "Download"

### Change Quality
1. Use the quality dropdown
2. Options: best, 1080p, 720p, 480p, 360p, 240p
3. Lower = faster download

### Change Output Directory
1. Click "Browse..." next to output directory
2. Select where to save
3. Click "Download"

## 📊 Quality Guide

| Quality | Use Case |
|---------|----------|
| **best** | Maximum quality (slowest) |
| **1080p** | Full HD - highest recommended |
| **720p** | Good balance of quality/size |
| **480p** | Standard - recommended for most |
| **360p** | Low quality - fastest |
| **240p** | Very low - extremely fast |

## 🎵 Format Guide

| Format | Best For |
|--------|----------|
| **mp4** | Universal compatibility (default) |
| **mkv** | Best quality preservation |
| **webm** | Web-friendly |
| **avi** | Older systems |
| **mov** | Mac compatibility |
| **flv** | Legacy systems |

## ❓ Troubleshooting

### "Python is not installed"
- Download from https://www.python.org/
- **Must check: "Add Python to PATH"** during installation

### "FFmpeg not found"
- Ensure FFmpeg is installed correctly
- Test: Open terminal and type `ffmpeg -version`
- If not found, add FFmpeg to system PATH

### GUI won't start
- Run: `pip install -r requirements.txt`
- Then try again

### Permission denied (Mac/Linux)
- Make executable: `chmod +x run.sh`
- Try again

### Download stops
- Check internet connection
- Run command again - it will resume
- Check available disk space

### Output folder not working
- Click "Browse..." to select a valid folder
- Make sure you have write permissions

## 💡 Tips & Tricks

1. **First time is slower** - Virtual environment and dependencies setup
   - Subsequent runs will be much faster

2. **Large playlists?** - Try audio-only for faster downloads
   - 10x faster than video download in most cases

3. **Slow internet?** - Try lower quality settings
   - 360p or 480p recommended

4. **Want MP3s?** - Check "Download Audio Only"
   - Automatically converts to MP3

5. **Preview content first** - Click "Get Info" button
   - See details before downloading

## 🔗 Getting YouTube URLs

### Playlist URL
1. Go to any YouTube playlist
2. Copy URL from address bar
3. Should contain `playlist?list=`

### Channel URL
1. Go to channel page
2. Copy URL from address bar
3. URL starts with `youtube.com/@` or `youtube.com/c/`

### Video URL
1. Go to video page
2. Copy URL from address bar
3. Should contain `watch?v=`

## 🚀 Next Steps

- Check `README.md` for advanced options
- See `examples.py` for programmatic usage
- Configure `config.py` for default settings

---

**Questions?** 
- See README.md for complete documentation
- Check if FFmpeg is installed: `ffmpeg -version`
- Try running with `--help` flag: `python main.py --help`

Happy downloading! 🎉
