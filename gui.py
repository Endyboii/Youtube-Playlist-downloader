"""
YouTube Downloader - Stylized PyQt6 GUI Application
Download YouTube playlists, channels, and single videos with a beautiful interface
"""

import sys
import os
from pathlib import Path
from typing import Optional, Dict, Any
from datetime import datetime
import threading

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QRadioButton, QButtonGroup, QComboBox,
    QCheckBox, QProgressBar, QTextEdit, QFileDialog, QMessageBox,
    QGroupBox, QFormLayout, QSpinBox, QTabWidget, QTableWidget, QTableWidgetItem,
    QHeaderView, QDialog, QDialogButtonBox
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QUrl, QSize
from PyQt6.QtGui import QFont, QColor, QIcon, QPixmap, QTextCursor
from PyQt6.QtWebEngineWidgets import QWebEngineView
import qdarkstyle

from downloader import YouTubePlaylistDownloader


class DownloadThread(QThread):
    """Thread for handling downloads without blocking UI"""
    progress_update = pyqtSignal(dict)
    finished = pyqtSignal(bool, str)
    
    def __init__(self, downloader: YouTubePlaylistDownloader, url: str, download_type: str):
        super().__init__()
        self.downloader = downloader
        self.url = url
        self.download_type = download_type
        self.is_running = True
    
    def run(self):
        try:
            success = False
            
            if self.download_type == "playlist":
                success = self.downloader.download_playlist(self.url, self.progress_callback)
            elif self.download_type == "channel":
                success = self.downloader.download_channel(self.url, self.progress_callback)
            elif self.download_type == "video":
                success = self.downloader.download_single(self.url)
            
            if success:
                self.finished.emit(True, f"✅ {self.download_type.capitalize()} downloaded successfully!")
            else:
                self.finished.emit(False, f"❌ Failed to download {self.download_type}")
        
        except Exception as e:
            self.finished.emit(False, f"❌ Error: {str(e)}")
    
    def progress_callback(self, d):
        """Callback for download progress"""
        if self.is_running:
            self.progress_update.emit(d)
    
    def stop(self):
        """Stop the download thread"""
        self.is_running = False


class YouTubeDownloaderGUI(QMainWindow):
    """Main GUI Application"""
    
    def __init__(self):
        super().__init__()
        self.downloader = None
        self.download_thread = None
        self.init_ui()
        self.apply_stylesheet()
    
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("🎵 YouTube Downloader")
        self.setGeometry(100, 100, 1000, 800)
        
        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # Layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # Title
        title = QLabel("🎵 YouTube Downloader")
        title_font = QFont("Segoe UI", 24, QFont.Weight.Bold)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title)
        
        # URL Input Group
        url_group = self.create_url_group()
        main_layout.addWidget(url_group)
        
        # Content Type Selection
        type_group = self.create_type_group()
        main_layout.addWidget(type_group)
        
        # Settings Group
        settings_group = self.create_settings_group()
        main_layout.addWidget(settings_group)
        
        # Download Button
        button_layout = QHBoxLayout()
        
        self.info_button = QPushButton("📋 Get Info")
        self.info_button.setMinimumHeight(40)
        self.info_button.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        self.info_button.clicked.connect(self.get_info)
        button_layout.addWidget(self.info_button)
        
        self.download_button = QPushButton("⬇️ Download")
        self.download_button.setMinimumHeight(40)
        self.download_button.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        self.download_button.clicked.connect(self.start_download)
        button_layout.addWidget(self.download_button)
        
        self.stop_button = QPushButton("⏹️ Stop")
        self.stop_button.setMinimumHeight(40)
        self.stop_button.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        self.stop_button.clicked.connect(self.stop_download)
        self.stop_button.setEnabled(False)
        button_layout.addWidget(self.stop_button)
        
        main_layout.addLayout(button_layout)
        
        # Progress Bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setTextVisible(True)
        self.progress_bar.setMinimumHeight(25)
        main_layout.addWidget(self.progress_bar)
        
        # Status/Log Area
        log_label = QLabel("📝 Log:")
        log_label.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        main_layout.addWidget(log_label)
        
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setMinimumHeight(150)
        self.log_text.setFont(QFont("Courier New", 9))
        main_layout.addWidget(self.log_text)
        
        main_widget.setLayout(main_layout)
    
    def create_url_group(self) -> QGroupBox:
        """Create URL input group"""
        group = QGroupBox("URL Input", self)
        group.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        
        layout = QVBoxLayout()
        
        url_label = QLabel("Enter YouTube URL:")
        url_label.setFont(QFont("Segoe UI", 10))
        layout.addWidget(url_label)
        
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("https://www.youtube.com/playlist?list=... or channel URL or video URL")
        self.url_input.setMinimumHeight(35)
        self.url_input.setFont(QFont("Segoe UI", 10))
        layout.addWidget(self.url_input)
        
        group.setLayout(layout)
        return group
    
    def create_type_group(self) -> QGroupBox:
        """Create content type selection group"""
        group = QGroupBox("Content Type", self)
        group.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        
        layout = QHBoxLayout()
        
        self.type_group = QButtonGroup()
        
        self.playlist_radio = QRadioButton("📋 Playlist")
        self.playlist_radio.setChecked(True)
        self.playlist_radio.setFont(QFont("Segoe UI", 10))
        self.type_group.addButton(self.playlist_radio, 0)
        layout.addWidget(self.playlist_radio)
        
        self.channel_radio = QRadioButton("🎬 Channel")
        self.channel_radio.setFont(QFont("Segoe UI", 10))
        self.type_group.addButton(self.channel_radio, 1)
        layout.addWidget(self.channel_radio)
        
        self.video_radio = QRadioButton("🎥 Single Video")
        self.video_radio.setFont(QFont("Segoe UI", 10))
        self.type_group.addButton(self.video_radio, 2)
        layout.addWidget(self.video_radio)
        
        layout.addStretch()
        group.setLayout(layout)
        return group
    
    def create_settings_group(self) -> QGroupBox:
        """Create download settings group"""
        group = QGroupBox("Download Settings", self)
        group.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        
        layout = QFormLayout()
        
        # Output directory
        output_layout = QHBoxLayout()
        self.output_input = QLineEdit()
        self.output_input.setText("downloads")
        self.output_input.setFont(QFont("Segoe UI", 9))
        output_layout.addWidget(self.output_input)
        
        browse_btn = QPushButton("Browse...")
        browse_btn.setMaximumWidth(100)
        browse_btn.clicked.connect(self.browse_output_dir)
        output_layout.addWidget(browse_btn)
        
        layout.addRow("Output Directory:", output_layout)
        
        # Quality
        quality_layout = QHBoxLayout()
        self.quality_combo = QComboBox()
        self.quality_combo.addItems(["best", "1080p", "720p", "480p", "360p", "240p"])
        self.quality_combo.setFont(QFont("Segoe UI", 9))
        quality_layout.addWidget(self.quality_combo)
        quality_layout.addStretch()
        layout.addRow("Quality:", quality_layout)
        
        # Format
        format_layout = QHBoxLayout()
        self.format_combo = QComboBox()
        self.format_combo.addItems(["mp4", "mkv", "webm", "avi", "mov", "flv"])
        self.format_combo.setFont(QFont("Segoe UI", 9))
        format_layout.addWidget(self.format_combo)
        format_layout.addStretch()
        layout.addRow("Format:", format_layout)
        
        # Audio only
        self.audio_only_check = QCheckBox("Download Audio Only (MP3)")
        self.audio_only_check.setFont(QFont("Segoe UI", 9))
        layout.addRow("", self.audio_only_check)
        
        group.setLayout(layout)
        return group
    
    def browse_output_dir(self):
        """Browse for output directory"""
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select Output Directory"
        )
        if directory:
            self.output_input.setText(directory)
    
    def get_info(self):
        """Get information about the content"""
        url = self.url_input.text().strip()
        
        if not url:
            QMessageBox.warning(self, "Error", "Please enter a URL")
            return
        
        try:
            self.log("⏳ Fetching information...")
            
            self.downloader = YouTubePlaylistDownloader(
                output_dir=self.output_input.text(),
                audio_only=self.audio_only_check.isChecked(),
                video_quality=self.quality_combo.currentText(),
                format_str=self.format_combo.currentText(),
            )
            
            download_type = self.get_selected_type()
            
            if download_type == "playlist":
                info = self.downloader.get_playlist_info(url)
                if info:
                    msg = (
                        f"📋 Playlist Information\n"
                        f"Title: {info['title']}\n"
                        f"Uploader: {info['uploader']}\n"
                        f"Videos: {info['count']}\n"
                        f"Description: {info['description'][:100]}..."
                    )
                    self.log(msg)
                    QMessageBox.information(self, "Playlist Info", msg)
            
            elif download_type == "channel":
                info = self.downloader.get_channel_info(url)
                if info:
                    msg = (
                        f"🎬 Channel Information\n"
                        f"Title: {info['title']}\n"
                        f"Uploader: {info['uploader']}\n"
                        f"Videos: {info['count']}\n"
                        f"Description: {info['description'][:100]}..."
                    )
                    self.log(msg)
                    QMessageBox.information(self, "Channel Info", msg)
            
            elif download_type == "video":
                info = self.downloader.get_single_video_info(url)
                if info:
                    duration_mins = info['duration'] // 60
                    msg = (
                        f"🎥 Video Information\n"
                        f"Title: {info['title']}\n"
                        f"Channel: {info['uploader']}\n"
                        f"Duration: {duration_mins} minutes\n"
                        f"Views: {info['view_count']:,}\n"
                        f"Description: {info['description'][:100]}..."
                    )
                    self.log(msg)
                    QMessageBox.information(self, "Video Info", msg)
        
        except Exception as e:
            error_msg = f"❌ Error fetching info: {str(e)}"
            self.log(error_msg)
            QMessageBox.critical(self, "Error", error_msg)
    
    def get_selected_type(self) -> str:
        """Get selected download type"""
        if self.playlist_radio.isChecked():
            return "playlist"
        elif self.channel_radio.isChecked():
            return "channel"
        else:
            return "video"
    
    def start_download(self):
        """Start the download"""
        url = self.url_input.text().strip()
        
        if not url:
            QMessageBox.warning(self, "Error", "Please enter a URL")
            return
        
        if self.download_thread and self.download_thread.isRunning():
            QMessageBox.warning(self, "In Progress", "A download is already in progress")
            return
        
        # Validate URL
        if "youtube.com" not in url and "youtu.be" not in url:
            QMessageBox.warning(self, "Error", "Invalid YouTube URL")
            return
        
        # Create downloader
        self.downloader = YouTubePlaylistDownloader(
            output_dir=self.output_input.text(),
            audio_only=self.audio_only_check.isChecked(),
            video_quality=self.quality_combo.currentText(),
            format_str=self.format_combo.currentText(),
        )
        
        download_type = self.get_selected_type()
        
        self.log(f"🚀 Starting {download_type} download...")
        self.log(f"URL: {url}")
        self.log(f"Output: {Path(self.output_input.text()).absolute()}")
        self.log(f"Quality: {self.quality_combo.currentText()}")
        self.log(f"Format: {self.format_combo.currentText()}")
        self.log(f"Audio Only: {self.audio_only_check.isChecked()}\n")
        
        # Disable buttons
        self.download_button.setEnabled(False)
        self.info_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.url_input.setEnabled(False)
        
        # Start download thread
        self.download_thread = DownloadThread(self.downloader, url, download_type)
        self.download_thread.progress_update.connect(self.on_progress_update)
        self.download_thread.finished.connect(self.on_download_finished)
        self.download_thread.start()
    
    def stop_download(self):
        """Stop the current download"""
        if self.download_thread and self.download_thread.isRunning():
            self.download_thread.stop()
            self.download_thread.wait()
            self.log("⏹️ Download stopped by user")
            
            self.download_button.setEnabled(True)
            self.info_button.setEnabled(True)
            self.stop_button.setEnabled(False)
            self.url_input.setEnabled(True)
            self.progress_bar.setValue(0)
    
    def on_progress_update(self, data: dict):
        """Handle progress updates"""
        if data.get("status") == "downloading":
            percent_str = data.get("_percent_str", "0%").replace("%", "").strip()
            try:
                percent = float(percent_str)
                self.progress_bar.setValue(int(percent))
            except:
                pass
            
            speed = data.get("_speed_str", "Unknown")
            eta = data.get("_eta_str", "Unknown")
            filename = data.get("filename", "")
            
            if filename and "filename" not in getattr(self, "_last_log", ""):
                self.log(f"📥 {Path(filename).name} - Speed: {speed}, ETA: {eta}")
                self._last_log = filename
        
        elif data.get("status") == "finished":
            filename = data.get("filename", "")
            self.log(f"✓ Finished: {Path(filename).name}")
            self.progress_bar.setValue(100)
    
    def on_download_finished(self, success: bool, message: str):
        """Handle download completion"""
        self.log(f"\n{message}")
        
        # Re-enable buttons
        self.download_button.setEnabled(True)
        self.info_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.url_input.setEnabled(True)
        
        if success:
            QMessageBox.information(self, "Success", message)
        else:
            QMessageBox.critical(self, "Error", message)
    
    def log(self, message: str):
        """Add a message to the log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_message = f"[{timestamp}] {message}"
        self.log_text.append(log_message)
        
        # Auto-scroll to bottom
        cursor = self.log_text.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        self.log_text.setTextCursor(cursor)
    
    def apply_stylesheet(self):
        """Apply dark stylesheet"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
                color: #ffffff;
            }
            QGroupBox {
                color: #ffffff;
                border: 2px solid #3d3d3d;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: bold;
                font-size: 11px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                left: 10px;
                padding: 0 3px 0 3px;
            }
            QLineEdit, QComboBox, QSpinBox {
                background-color: #2d2d2d;
                color: #ffffff;
                border: 1px solid #3d3d3d;
                border-radius: 4px;
                padding: 5px;
                font-size: 10px;
            }
            QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
                border: 2px solid #0d7377;
            }
            QPushButton {
                background-color: #0d7377;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px;
                font-weight: bold;
                font-size: 10px;
            }
            QPushButton:hover {
                background-color: #14a085;
            }
            QPushButton:pressed {
                background-color: #0a5a61;
            }
            QPushButton:disabled {
                background-color: #3d3d3d;
                color: #777777;
            }
            QProgressBar {
                border: 1px solid #3d3d3d;
                border-radius: 4px;
                background-color: #2d2d2d;
                text-align: center;
                color: white;
            }
            QProgressBar::chunk {
                background-color: #0d7377;
            }
            QTextEdit {
                background-color: #2d2d2d;
                color: #00ff00;
                border: 1px solid #3d3d3d;
                border-radius: 4px;
                font-family: Courier New;
                font-size: 9px;
            }
            QCheckBox {
                color: #ffffff;
                spacing: 5px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }
            QCheckBox::indicator:unchecked {
                background-color: #2d2d2d;
                border: 1px solid #3d3d3d;
                border-radius: 3px;
            }
            QCheckBox::indicator:checked {
                background-color: #0d7377;
                border: 1px solid #0d7377;
                border-radius: 3px;
            }
            QRadioButton {
                color: #ffffff;
                spacing: 5px;
            }
            QRadioButton::indicator {
                width: 18px;
                height: 18px;
            }
            QRadioButton::indicator:unchecked {
                background-color: #2d2d2d;
                border: 1px solid #3d3d3d;
                border-radius: 9px;
            }
            QRadioButton::indicator:checked {
                background-color: #0d7377;
                border: 1px solid #0d7377;
                border-radius: 9px;
            }
            QLabel {
                color: #ffffff;
            }
        """)


def main():
    """Main entry point"""
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    window = YouTubeDownloaderGUI()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
