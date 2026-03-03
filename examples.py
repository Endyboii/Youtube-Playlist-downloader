"""
Example usage of the YouTubePlaylistDownloader library
This shows how to use the downloader programmatically
"""

from downloader import YouTubePlaylistDownloader
import json


def example_basic_download():
    """Example 1: Basic playlist download"""
    print("=" * 60)
    print("Example 1: Basic Playlist Download")
    print("=" * 60)
    
    downloader = YouTubePlaylistDownloader(output_dir="downloads")
    
    playlist_url = "https://www.youtube.com/playlist?list=YOUR_PLAYLIST_ID"
    
    success = downloader.download_playlist(playlist_url)
    
    if success:
        print("✅ Download completed successfully!")
    else:
        print("❌ Download failed!")


def example_get_info():
    """Example 2: Get playlist information without downloading"""
    print("\n" + "=" * 60)
    print("Example 2: Get Playlist Information")
    print("=" * 60)
    
    downloader = YouTubePlaylistDownloader()
    
    playlist_url = "https://www.youtube.com/playlist?list=YOUR_PLAYLIST_ID"
    
    info = downloader.get_playlist_info(playlist_url)
    
    if info:
        print("\nPlaylist Information:")
        print(json.dumps(info, indent=2))
    else:
        print("Failed to fetch playlist information")


def example_audio_only():
    """Example 3: Download as audio only (MP3)"""
    print("\n" + "=" * 60)
    print("Example 3: Download Audio Only (MP3)")
    print("=" * 60)
    
    downloader = YouTubePlaylistDownloader(
        output_dir="downloads/music",
        audio_only=True,
    )
    
    playlist_url = "https://www.youtube.com/playlist?list=YOUR_PLAYLIST_ID"
    
    success = downloader.download_playlist(playlist_url)
    
    if success:
        print("✅ Audio download completed successfully!")
    else:
        print("❌ Audio download failed!")


def example_custom_quality():
    """Example 4: Download with custom quality"""
    print("\n" + "=" * 60)
    print("Example 4: Download with Custom Quality")
    print("=" * 60)
    
    downloader = YouTubePlaylistDownloader(
        output_dir="downloads/720p",
        video_quality="720p",
        format_str="mkv",
    )
    
    playlist_url = "https://www.youtube.com/playlist?list=YOUR_PLAYLIST_ID"
    
    success = downloader.download_playlist(playlist_url)
    
    if success:
        print("✅ High-quality download completed successfully!")
    else:
        print("❌ Download failed!")


def example_with_progress():
    """Example 5: Download with progress tracking"""
    print("\n" + "=" * 60)
    print("Example 5: Download with Progress Tracking")
    print("=" * 60)
    
    downloader = YouTubePlaylistDownloader(output_dir="downloads")
    
    playlist_url = "https://www.youtube.com/playlist?list=YOUR_PLAYLIST_ID"
    
    # Define a custom progress hook
    def progress_hook(d):
        if d["status"] == "downloading":
            percent = d.get("_percent_str", "Unknown")
            speed = d.get("_speed_str", "Unknown")
            eta = d.get("_eta_str", "Unknown")
            print(f"  Downloading: {percent} at {speed} (ETA: {eta})")
        elif d["status"] == "finished":
            filename = d.get("filename", "file")
            print(f"  ✓ Finished: {filename}")
    
    success = downloader.download_playlist(playlist_url, progress_hook)
    
    if success:
        print("✅ Download with progress completed!")
    else:
        print("❌ Download failed!")


def main():
    """Run all examples"""
    print("\n")
    print("🎵 YouTube Playlist Downloader - Examples")
    print("=" * 60)
    print("\nThese are examples of how to use the YouTubePlaylistDownloader")
    print("library programmatically.\n")
    
    print("IMPORTANT: Replace 'YOUR_PLAYLIST_ID' with actual playlist IDs")
    print("from YouTube URLs like:")
    print("https://www.youtube.com/playlist?list=PLxxxxxxxxxxxxxx\n")
    
    print("Choose an example to run (uncomment in main()):")
    print("1. example_basic_download() - Basic download")
    print("2. example_get_info() - Get playlist info")
    print("3. example_audio_only() - Download as MP3")
    print("4. example_custom_quality() - Custom quality")
    print("5. example_with_progress() - With progress tracking")
    
    # Uncomment the example you want to run:
    # example_basic_download()
    # example_get_info()
    # example_audio_only()
    # example_custom_quality()
    # example_with_progress()
    
    print("\n" + "=" * 60)
    print("For command-line usage, run: python main.py --help")
    print("=" * 60)


if __name__ == "__main__":
    main()
