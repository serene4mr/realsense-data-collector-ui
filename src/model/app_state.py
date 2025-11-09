"""
Application state management.
Tracks recording status, frame counts, and session information.
"""

import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AppState:
    """
    Manages application state for data collection.
    
    Tracks:
    - Recording status (idle/recording)
    - Frame counts
    - Output directory
    - Session timing
    """
    
    def __init__(self):
        """Initialize application state"""
        self.is_recording = False
        self.frame_count = 0
        self.output_dir = None
        self.session_start_time = None
        self.session_dir = None
        
        logger.info("AppState initialized")
    
    def start_recording(self, output_dir, session_dir):
        """
        Start recording session.
        
        Args:
            output_dir: str, base output directory
            session_dir: str, specific session directory
        """
        self.is_recording = True
        self.frame_count = 0
        self.output_dir = output_dir
        self.session_dir = session_dir
        self.session_start_time = datetime.now()
        
        logger.info(f"Recording started: {session_dir}")
    
    def stop_recording(self):
        """Stop recording session"""
        self.is_recording = False
        duration = (datetime.now() - self.session_start_time).total_seconds()
        
        logger.info(f"Recording stopped: {self.frame_count} frames, {duration:.1f}s")
    
    def increment_frame_count(self):
        """Increment frame counter"""
        self.frame_count += 1
    
    def get_session_info(self):
        """
        Get current session information.
        
        Returns:
            dict: session info
        """
        duration = None
        if self.session_start_time:
            duration = (datetime.now() - self.session_start_time).total_seconds()
        
        return {
            'is_recording': self.is_recording,
            'frame_count': self.frame_count,
            'output_dir': self.output_dir,
            'session_dir': self.session_dir,
            'duration_seconds': duration
        }
