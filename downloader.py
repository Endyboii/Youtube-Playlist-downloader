"""
YouTube Playlist Downloader Module
Handles downloading videos from YouTube playlists
"""

import os
from pathlib import Path
from typing import Optional, Callable, Dict, Any
import yt_dlp


class DownloadProgress:
    """Data class for download progress"""
    def __init__(self, status: str, total_count: int = 0, current_count: int = 0):
        self.status = status
        self.total_count = total_count
        self.current_count = current_count


class YouTubePlaylistDownloader:
    """Main class for downloading YouTube playlists"""
    
    def __init__(
        self,
        output_dir: str = "downloads",
        audio_only: bool = False,
        video_quality: str = "best",
        format_str: str = "mp4",
    ):
        """
        Initialize the downloader
        
        Args:
            output_dir: Directory to save downloads
            audio_only: If True, download only audio
            video_quality: Video quality preference
            format_str: Output format
        """
        self.output_dir = output_dir
        self.audio_only = audio_only
        self.video_quality = video_quality
        self.format_str = format_str
        
        # Create output directory if it doesn't exist
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
    
    def _get_ydl_opts(self, is_info_only: bool = False) -> Dict[str, Any]:
        """
        Get yt-dlp options based on configuration
        
        Args:
            is_info_only: If True, configure for info extraction only
            
        Returns:
            Dictionary of yt-dlp options
        """
        opts = {
            "quiet": False,
            "no_warnings": False,
            "progress_hooks": [],
        }
        
        if is_info_only:
            return opts
        
        # Output template
        output_template = os.path.join(
            self.output_dir,
            "%(playlist_title)s",
            "%(title)s.%(ext)s"
        )
        
        opts["outtmpl"] = output_template
        opts["ignoreerrors"] = True
        opts["continue_dl"] = True
        opts["no_color"] = False
        
        if self.audio_only:
            # Download as audio
            opts["format"] = "bestaudio/best"
            opts["postprocessors"] = [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ]
        else:
            # Download video with audio
            if self.video_quality == "best":
                opts["format"] = "bestvideo+bestaudio/best"
            else:
                # Parse quality like "720p" or "480p"
                height = self.video_quality.replace("p", "")
                opts["format"] = f"bestvideo[height<={height}]+bestaudio/best"
        
        # Add subtitle support (optional - comment out if not needed)
        opts["writesubtitles"] = True
        opts["skip_unavailable_fragments"] = True
        
        return opts
    
    def get_playlist_info(self, playlist_url: str) -> Optional[Dict[str, Any]]:
        """
        Extract playlist information without downloading
        
        Args:
            playlist_url: URL of the YouTube playlist
            
        Returns:
            Dictionary containing playlist information
        """
        try:
            opts = {
                "quiet": True,
                "no_warnings": True,
                "extract_flat": "in_playlist",
            }
            
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(playlist_url, download=False)
            
            return {
                "title": info.get("title", "Unknown"),
                "uploader": info.get("uploader", "Unknown"),
                "count": len(info.get("entries", [])),
                "description": info.get("description", ""),
                "playlist_id": info.get("id", ""),
            }
        except Exception as e:
            print(f"Error fetching playlist info: {e}")
            return None
    
    def download_playlist(
        self,
        playlist_url: str,
        progress_hook: Optional[Callable[[Dict], None]] = None,
    ) -> bool:
        """
        Download entire playlist
        
        Args:
            playlist_url: URL of the YouTube playlist
            progress_hook: Optional callback for progress updates
            
        Returns:
            True if successful, False otherwise
        """
        try:
            opts = self._get_ydl_opts()
            
            # Add progress hook if provided
            if progress_hook:
                def hook_wrapper(d):
                    progress_hook(d)
                opts["progress_hooks"] = [hook_wrapper]
            else:
                # Default progress hook
                def default_hook(d):
                    if d["status"] == "downloading":
                        print(f"Downloading: {d.get('_filename', 'Video')}")
                    elif d["status"] == "finished":
                        print(f"Finished: {d.get('_filename', 'Video')}")
                
                opts["progress_hooks"] = [default_hook]
            
            with yt_dlp.YoutubeDL(opts) as ydl:
                print(f"Starting download from: {playlist_url}")
                ydl.download([playlist_url])
            
            return True
        except Exception as e:
            print(f"Error downloading playlist: {e}")
            return False
    
    def download_single(self, video_url: str) -> bool:
        """
        Download a single video
        
        Args:
            video_url: URL of the video
            
        Returns:
            True if successful, False otherwise
        """
        try:
            opts = self._get_ydl_opts()
            opts["outtmpl"] = os.path.join(self.output_dir, "%(title)s.%(ext)s")
            
            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([video_url])
            
            return True
        except Exception as e:
            print(f"Error downloading video: {e}")
            return False
    
    def get_channel_info(self, channel_url: str) -> Optional[Dict[str, Any]]:
        """
        Extract channel information without downloading
        
        Args:
            channel_url: URL of the YouTube channel
            
        Returns:
            Dictionary containing channel information
        """
        try:
            opts = {
                "quiet": True,
                "no_warnings": True,
                "extract_flat": "in_playlist",
            }
            
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(channel_url, download=False)
            
            return {
                "title": info.get("title", "Unknown"),
                "uploader": info.get("uploader", "Unknown"),
                "count": len(info.get("entries", [])),
                "description": info.get("description", ""),
                "channel_id": info.get("id", ""),
                "thumbnail": info.get("thumbnail", ""),
            }
        except Exception as e:
            print(f"Error fetching channel info: {e}")
            return None
    
    def download_channel(
        self,
        channel_url: str,
        progress_hook: Optional[Callable[[Dict], None]] = None,
    ) -> bool:
        """
        Download entire channel
        
        Args:
            channel_url: URL of the YouTube channel
            progress_hook: Optional callback for progress updates
            
        Returns:
            True if successful, False otherwise
        """
        try:
            opts = self._get_ydl_opts()
            
            # Format for channel - organized by uploader
            opts["outtmpl"] = os.path.join(
                self.output_dir,
                "%(uploader)s",
                "%(title)s.%(ext)s"
            )
            
            # Add progress hook if provided
            if progress_hook:
                def hook_wrapper(d):
                    progress_hook(d)
                opts["progress_hooks"] = [hook_wrapper]
            
            with yt_dlp.YoutubeDL(opts) as ydl:
                print(f"Starting channel download from: {channel_url}")
                ydl.download([channel_url])
            
            return True
        except Exception as e:
            print(f"Error downloading channel: {e}")
            return False
    
    def get_single_video_info(self, video_url: str) -> Optional[Dict[str, Any]]:
        """
        Extract single video information
        
        Args:
            video_url: URL of the YouTube video
            
        Returns:
            Dictionary containing video information
        """
        try:
            opts = {
                "quiet": True,
                "no_warnings": True,
            }
            
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(video_url, download=False)
            
            return {
                "title": info.get("title", "Unknown"),
                "uploader": info.get("uploader", "Unknown"),
                "duration": info.get("duration", 0),
                "description": info.get("description", ""),
                "video_id": info.get("id", ""),
                "thumbnail": info.get("thumbnail", ""),
                "view_count": info.get("view_count", 0),
            }
        except Exception as e:
            print(f"Error fetching video info: {e}")
            return None
