"""
Main application window for RealSense Data Collector.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QStatusBar, QMenuBar, QMenu
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import logging

logger = logging.getLogger(__name__)


class MainWindow(QMainWindow):
    """
    Main application window.
    
    Layout:
    ┌─────────────────────────────────────────┐
    │ File  Help                              │
    ├─────────────────────────────────────────┤
    │  [RGB Display]         [Depth Display]  │
    │                                         │
    ├──────────────────┬──────────────────────┤
    │  [Connect] [Rec] │  FPS: 30  Frames: 0 │
    │  [Stop] [Browse] │  Status: Ready      │
    └──────────────────┴──────────────────────┘
    """
    
    def __init__(self):
        """Initialize main window"""
        super().__init__()
        self.setWindowTitle("RealSense Data Collector")
        self.setGeometry(100, 100, 1600, 900)
        
        self.init_ui()
        logger.info("MainWindow initialized")
    
    def init_ui(self):
        """Initialize user interface"""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout()
        
        # === Display Section ===
        display_layout = QHBoxLayout()
        
        # RGB Display
        self.rgb_display = QLabel("RGB Feed")
        self.rgb_display.setMinimumSize(640, 480)
        self.rgb_display.setStyleSheet("border: 1px solid black; background-color: black;")
        display_layout.addWidget(self.rgb_display)
        
        # Depth Display
        self.depth_display = QLabel("Depth Feed")
        self.depth_display.setMinimumSize(640, 480)
        self.depth_display.setStyleSheet("border: 1px solid black; background-color: black;")
        display_layout.addWidget(self.depth_display)
        
        main_layout.addLayout(display_layout, stretch=1)
        
        # === Control Section ===
        control_layout = QHBoxLayout()
        
        # Connect button
        self.connect_btn = QPushButton("Connect Camera")
        self.connect_btn.clicked.connect(self.on_connect_clicked)
        control_layout.addWidget(self.connect_btn)
        
        # Record button
        self.record_btn = QPushButton("Record")
        self.record_btn.setEnabled(False)
        self.record_btn.clicked.connect(self.on_record_clicked)
        control_layout.addWidget(self.record_btn)
        
        # Stop button
        self.stop_btn = QPushButton("Stop")
        self.stop_btn.setEnabled(False)
        self.stop_btn.clicked.connect(self.on_stop_clicked)
        control_layout.addWidget(self.stop_btn)
        
        # Browse directory button
        self.browse_btn = QPushButton("Browse Output Dir")
        self.browse_btn.clicked.connect(self.on_browse_clicked)
        control_layout.addWidget(self.browse_btn)
        
        main_layout.addLayout(control_layout)
        
        # === Status Section ===
        status_layout = QHBoxLayout()
        
        self.status_label = QLabel("Status: Ready")
        status_layout.addWidget(self.status_label)
        
        self.fps_label = QLabel("FPS: --")
        status_layout.addWidget(self.fps_label)
        
        self.frame_count_label = QLabel("Frames: 0")
        status_layout.addWidget(self.frame_count_label)
        
        main_layout.addLayout(status_layout)
        
        central_widget.setLayout(main_layout)
        
        # === Menu Bar ===
        self.create_menu_bar()
        
        # === Status Bar ===
        self.statusBar().showMessage("Ready")
    
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        exit_action = file_menu.addAction("Exit")
        exit_action.triggered.connect(self.close)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        about_action = help_menu.addAction("About")
        about_action.triggered.connect(self.on_about_clicked)
    
    # === Signal Handlers ===
    
    def on_connect_clicked(self):
        """Connect button clicked"""
        logger.info("Connect button clicked")
        # Will be connected to controller
        self.statusBar().showMessage("Connecting...")
    
    def on_record_clicked(self):
        """Record button clicked"""
        logger.info("Record button clicked")
        # Will be connected to controller
        self.statusBar().showMessage("Recording...")
        self.record_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
    
    def on_stop_clicked(self):
        """Stop button clicked"""
        logger.info("Stop button clicked")
        # Will be connected to controller
        self.statusBar().showMessage("Stopped recording")
        self.record_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
    
    def on_browse_clicked(self):
        """Browse directory button clicked"""
        logger.info("Browse button clicked")
        directory = QFileDialog.getExistingDirectory(self, "Select Output Directory")
        if directory:
            logger.info(f"Selected directory: {directory}")
            self.statusBar().showMessage(f"Output: {directory}")
    
    def on_about_clicked(self):
        """About menu clicked"""
        from PyQt5.QtWidgets import QMessageBox
        QMessageBox.information(
            self,
            "About",
            "RealSense Data Collector v1.0\n\n"
            "Captures aligned RGB-D data from Intel RealSense D456"
        )
    
    # === Display Update Methods ===
    
    def update_rgb_display(self, rgb_array):
        """
        Update RGB display with new frame.
        
        Args:
            rgb_array: numpy array (H, W, 3), uint8
        """
        # Convert to QPixmap and display
        # (implementation will be in next step)
        pass
    
    def update_depth_display(self, depth_array):
        """
        Update depth display with new frame.
        
        Args:
            depth_array: numpy array (H, W, 3), uint8 (already colormapped)
        """
        # Convert to QPixmap and display
        # (implementation will be in next step)
        pass
    
    def update_status(self, fps, frame_count, is_recording):
        """
        Update status displays.
        
        Args:
            fps: float, frames per second
            frame_count: int, total frames captured
            is_recording: bool, recording status
        """
        self.fps_label.setText(f"FPS: {fps:.1f}")
        self.frame_count_label.setText(f"Frames: {frame_count}")
        
        if is_recording:
            self.status_label.setText("Status: Recording")
            self.record_btn.setEnabled(False)
            self.stop_btn.setEnabled(True)
        else:
            self.status_label.setText("Status: Ready")
            self.record_btn.setEnabled(True)
            self.stop_btn.setEnabled(False)
