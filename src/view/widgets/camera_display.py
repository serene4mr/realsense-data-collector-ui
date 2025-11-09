"""
Camera display widgets for PyQt5.
"""

from PyQt5.QtWidgets import QLabel
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import Qt
import numpy as np
import cv2
import logging

logger = logging.getLogger(__name__)


class CameraDisplay(QLabel):
    """
    Efficient image display widget for camera frames.
    Converts numpy arrays to QPixmap for display.
    """
    
    def __init__(self):
        """Initialize display widget"""
        super().__init__()
        self.setMinimumSize(640, 480)
        self.setScaledContents(True)
        self.setAlignment(Qt.AlignCenter)
        self.setStyleSheet("border: 1px solid gray; background-color: black;")
    
    def update_frame(self, frame_array):
        """
        Update display with new frame.
        
        Args:
            frame_array: numpy array, uint8
                - For RGB: (H, W, 3) in BGR format
                - For depth: (H, W, 3) in RGB format (colormap)
        """
        if frame_array is None or frame_array.size == 0:
            return
        
        try:
            # Convert numpy array to QPixmap
            pixmap = self.numpy_to_pixmap(frame_array)
            self.setPixmap(pixmap)
        except Exception as e:
            logger.error(f"Error updating display: {e}")
    
    @staticmethod
    def numpy_to_pixmap(array):
        """
        Convert numpy array to QPixmap for display.
        
        Args:
            array: numpy array, uint8
                - RGB/BGR: (H, W, 3)
                - Grayscale: (H, W)
        
        Returns:
            QPixmap
        """
        # Handle different array formats
        if len(array.shape) == 3 and array.shape[2] == 3:
            # RGB/BGR image
            height, width, channel = array.shape
            
            # Convert BGR (OpenCV) to RGB (Qt) if needed
            if array.shape[2] == 3:
                array = cv2.cvtColor(array, cv2.COLOR_BGR2RGB)
            
            bytes_per_line = 3 * width
            q_img = QImage(
                array.data,
                width,
                height,
                bytes_per_line,
                QImage.Format_RGB888
            )
        else:
            # Grayscale
            height, width = array.shape
            bytes_per_line = width
            q_img = QImage(
                array.data,
                width,
                height,
                bytes_per_line,
                QImage.Format_Grayscale8
            )
        
        # Create pixmap from QImage
        pixmap = QPixmap.fromImage(q_img)
        return pixmap
