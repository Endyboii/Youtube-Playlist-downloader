#!/usr/bin/env python3
"""
YouTube Playlist Downloader - A stylized tool for downloading YouTube playlists, channels, and videos
Supports both CLI and GUI interfaces
"""

import sys
from pathlib import Path
from typing import Optional
import typer
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, DownloadColumn, BarColumn, TextColumn, TimeRemainingColumn
from rich.table import Table
from rich.theme import Theme

from downloader import YouTubePlaylistDownloader, DownloadProgress

# Create a custom console with stylized theme
custom_theme = Theme({
    "info": "cyan",
    "success": "bold green",
    "warning": "bold yellow",
    "error": "bold red",
    "muted": "dim white",
})

console = Console(theme=custom_theme)
app = typer.Typer(help="🎵 Download YouTube playlists with style!")


def print_header():
    """Display the stylized header"""
    header_panel = Panel(
        "[bold cyan]🎵 YouTube Playlist Downloader[/bold cyan]\n"
        "[dim]Download entire playlists from YouTube with ease[/dim]",
        style="cyan",
        expand=False,
        padding=(1, 2),
    )
    console.print(header_panel)


def print_download_info(playlist_url: str, output_dir: str):
    """Display download information table"""
    table = Table(title="[bold]📥 Download Configuration[/bold]", show_header=True, header_style="bold cyan")
    table.add_column("Parameter", style="cyan")
    table.add_column("Value", style="green")
    
    table.add_row("Playlist URL", f"[dim]{playlist_url}[/dim]")
    table.add_row("Output Directory", f"[dim]{output_dir}[/dim]")
    
    console.print(table)
    console.print()


@app.command()
def download(
    playlist_url: str = typer.Argument(..., help="URL of the YouTube playlist, channel, or video"),
    output_dir: str = typer.Option(
        "downloads",
        "--output",
        "-o",
        help="Output directory for downloaded content",
    ),
    audio_only: bool = typer.Option(
        False,
        "--audio-only",
        "-a",
        help="Download only audio (MP3)",
    ),
    video_quality: str = typer.Option(
        "best",
        "--quality",
        "-q",
        help="Video quality (best, 720p, 480p, 360p, etc.)",
    ),
    format_str: str = typer.Option(
        "mp4",
        "--format",
        "-f",
        help="Output format (mp4, mkv, webm, etc.)",
    ),
    content_type: str = typer.Option(
        "auto",
        "--type",
        "-t",
        help="Content type: playlist, channel, or video (auto-detect if 'auto')",
    ),
):
    """Download YouTube content (playlist, channel, or single video)"""
    
    print_header()
    
    # Validate URL
    if not playlist_url.strip():
        console.print("[error]❌ URL cannot be empty[/error]")
        raise typer.Exit(code=1)
    
    if "youtube.com" not in playlist_url and "youtu.be" not in playlist_url:
        console.print("[error]❌ Invalid YouTube URL[/error]")
        raise typer.Exit(code=1)
    
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    print_download_info(playlist_url, str(output_path.absolute()))
    
    # Initialize downloader
    downloader = YouTubePlaylistDownloader(
        output_dir=str(output_path),
        audio_only=audio_only,
        video_quality=video_quality,
        format_str=format_str,
    )
    
    console.print("[info]⏳ Fetching content information...[/info]\n")
    
    try:
        # Detect or use specified content type
        if content_type == "auto":
            # Auto-detect based on URL
            if "playlist" in playlist_url:
                detected_type = "playlist"
            elif "channel" in playlist_url or "/c/" in playlist_url or "@" in playlist_url:
                detected_type = "channel"
            else:
                detected_type = "video"
        else:
            detected_type = content_type.lower()
        
        # Get appropriate info
        if detected_type == "playlist":
            info = downloader.get_playlist_info(playlist_url)
            content_name = "Playlist"
        elif detected_type == "channel":
            info = downloader.get_channel_info(playlist_url)
            content_name = "Channel"
        else:
            info = downloader.get_single_video_info(playlist_url)
            content_name = "Video"
        
        if not info:
            console.print(f"[error]❌ Could not fetch {content_name.lower()} information[/error]")
            raise typer.Exit(code=1)
        
        # Display content info
        info_table = Table(show_header=True, header_style="bold cyan")
        info_table.add_column("Info", style="cyan")
        info_table.add_column("Value", style="yellow")
        info_table.add_row("Type", content_name)
        info_table.add_row("Title", f"[bold]{info.get('title', 'N/A')}[/bold]")
        info_table.add_row("Creator", info.get("uploader", "N/A"))
        
        if "count" in info:
            info_table.add_row("Items", str(info['count']))
        if "duration" in info:
            duration_mins = info['duration'] // 60
            info_table.add_row("Duration", f"{duration_mins} minutes")
        if "view_count" in info:
            info_table.add_row("Views", f"{info['view_count']:,}")
        
        info_table.add_row("Download Type", "🎵 Audio Only" if audio_only else "🎬 Video + Audio")
        info_table.add_row("Quality", video_quality)
        
        console.print(info_table)
        console.print()
        
        # Confirm download
        confirm = typer.confirm(f"[info]Ready to download?[/info]")
        if not confirm:
            console.print("[warning]⚠️ Download cancelled[/warning]")
            raise typer.Exit()
        
        console.print("\n[info]🚀 Starting download...[/info]\n")
        
        # Determine total for progress bar
        total_items = info.get("count", 1)
        
        # Download with progress bar
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            TimeRemainingColumn(),
            console=console,
        ) as progress:
            task_id = progress.add_task("[cyan]Downloading...", total=total_items)
            
            def progress_hook(progress_data):
                if progress_data.get("status") == "downloading":
                    progress.update(task_id, advance=0.1)
                elif progress_data.get("status") == "finished":
                    progress.advance(task_id)
            
            # Download based on type
            if detected_type == "playlist":
                success = downloader.download_playlist(playlist_url, progress_hook)
            elif detected_type == "channel":
                success = downloader.download_channel(playlist_url, progress_hook)
            else:
                success = downloader.download_single(playlist_url)
        
        if success:
            console.print("\n[success]✅ Download completed successfully![/success]\n")
        else:
            console.print("\n[error]❌ Download encountered errors[/error]\n")
        
        # Show summary
        summary_table = Table(title="[bold]📊 Download Summary[/bold]", show_header=True, header_style="bold green")
        summary_table.add_column("Statistic", style="cyan")
        summary_table.add_column("Value", style="green")
        summary_table.add_row("Type", content_name)
        summary_table.add_row("Output Directory", str(output_path.absolute()))
        
        console.print(summary_table)
        
    except KeyboardInterrupt:
        console.print("\n[warning]⚠️ Download interrupted by user[/warning]")
        raise typer.Exit()
    except Exception as e:
        console.print(f"[error]❌ Error: {str(e)}[/error]")
        raise typer.Exit(code=1)


@app.command()
def info(
    url: str = typer.Argument(..., help="URL of the YouTube playlist, channel, or video"),
    content_type: str = typer.Option(
        "auto",
        "--type",
        "-t",
        help="Content type: playlist, channel, or video (auto-detect if 'auto')",
    ),
):
    """Get information about YouTube content without downloading"""
    
    print_header()
    console.print("[info]⏳ Fetching content information...[/info]\n")
    
    try:
        downloader = YouTubePlaylistDownloader()
        
        # Detect or use specified content type
        if content_type == "auto":
            if "playlist" in url:
                detected_type = "playlist"
            elif "channel" in url or "/c/" in url or "@" in url:
                detected_type = "channel"
            else:
                detected_type = "video"
        else:
            detected_type = content_type.lower()
        
        # Get appropriate info
        if detected_type == "playlist":
            playlist_info = downloader.get_playlist_info(url)
            
            if not playlist_info:
                console.print("[error]❌ Could not fetch playlist information[/error]")
                raise typer.Exit(code=1)
            
            info_table = Table(title="[bold]📋 Playlist Details[/bold]", show_header=True, header_style="bold cyan")
            info_table.add_column("Property", style="cyan")
            info_table.add_column("Value", style="yellow")
            
            info_table.add_row("Title", f"[bold]{playlist_info.get('title', 'N/A')}[/bold]")
            info_table.add_row("Uploader", playlist_info.get("uploader", "N/A"))
            info_table.add_row("Total Videos", str(playlist_info.get("count", "N/A")))
            info_table.add_row("Description", playlist_info.get("description", "N/A")[:100] + "...")
            
            console.print(info_table)
        
        elif detected_type == "channel":
            channel_info = downloader.get_channel_info(url)
            
            if not channel_info:
                console.print("[error]❌ Could not fetch channel information[/error]")
                raise typer.Exit(code=1)
            
            info_table = Table(title="[bold]🎬 Channel Details[/bold]", show_header=True, header_style="bold cyan")
            info_table.add_column("Property", style="cyan")
            info_table.add_column("Value", style="yellow")
            
            info_table.add_row("Title", f"[bold]{channel_info.get('title', 'N/A')}[/bold]")
            info_table.add_row("Creator", channel_info.get("uploader", "N/A"))
            info_table.add_row("Total Videos", str(channel_info.get("count", "N/A")))
            info_table.add_row("Description", channel_info.get("description", "N/A")[:100] + "...")
            
            console.print(info_table)
        
        else:  # video
            video_info = downloader.get_single_video_info(url)
            
            if not video_info:
                console.print("[error]❌ Could not fetch video information[/error]")
                raise typer.Exit(code=1)
            
            duration_mins = video_info.get('duration', 0) // 60
            
            info_table = Table(title="[bold]🎥 Video Details[/bold]", show_header=True, header_style="bold cyan")
            info_table.add_column("Property", style="cyan")
            info_table.add_column("Value", style="yellow")
            
            info_table.add_row("Title", f"[bold]{video_info.get('title', 'N/A')}[/bold]")
            info_table.add_row("Channel", video_info.get("uploader", "N/A"))
            info_table.add_row("Duration", f"{duration_mins} minutes")
            info_table.add_row("Views", f"{video_info.get('view_count', 0):,}")
            info_table.add_row("Description", video_info.get("description", "N/A")[:100] + "...")
            
            console.print(info_table)
        
        console.print()
        
    except Exception as e:
        console.print(f"[error]❌ Error: {str(e)}[/error]")
        raise typer.Exit(code=1)


def main():
    """Main entry point"""
    try:
        app()
    except KeyboardInterrupt:
        console.print("\n[warning]Program interrupted[/warning]")


@app.callback(invoke_without_command=True)
def gui_launcher(ctx: typer.Context):
    """GUI launcher - runs GUI if no command is specified"""
    if ctx.invoked_subcommand is None:
        # Check for --gui flag
        if "--gui" in sys.argv or "-g" in sys.argv:
            try:
                from gui import main as gui_main
                gui_main()
            except ImportError:
                console.print("[error]❌ GUI dependencies not installed. Run: pip install PyQt6[/error]")
                console.print("[info]Or use the CLI: python main.py download <url>[/info]")
                raise typer.Exit(code=1)
            except Exception as e:
                console.print(f"[error]❌ Error launching GUI: {str(e)}[/error]")
                raise typer.Exit(code=1)
        else:
            # Show default help
            app(["--help"])


if __name__ == "__main__":
    main()
