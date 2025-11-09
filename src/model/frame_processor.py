# src/model/frame_processor.py
"""
Frame processing for visualization and storage.
Handles conversion of raw camera frames to display-ready formats.
"""

import numpy as np
import cv2
import logging

logger = logging.getLogger(__name__)

class FrameProcessor:
    """
    Processes RGB and depth frames for display and storage.
    
    Responsibilities:
    - Apply colormap to depth for visualization
    - Convert frame formats for GUI display
    - Resize frames if needed
    """

    def __init__(self):
        """Initialize frame processor"""
        self.colormap = cv2.COLORMAP_JET  # Default colormap
        logger.info("FrameProcessor initialized")

    def process_depth_for_display(self, depth_array):
        """
        Convert raw depth array to RGB colormap for visualization.
        
        Args:
            depth_array: numpy array (H, W), dtype uint16, millimeters
        
        Returns:
            numpy array (H, W, 3), dtype uint8, RGB colormap
        
        Example:
            processor = FrameProcessor()
            depth_viz = processor.process_depth_for_display(depth)
            cv2.imshow("Depth", depth_viz)
        """
        # Normalize depth to 0-255 range for visualization
        # Scale factor: 0.03 works well for typical indoor scenes (0-10m)
        depth_normalized = cv2.convertScaleAbs(depth_array, alpha=0.03)
        
        # Apply colormap (JET: blue=close, red=far)
        depth_colormap = cv2.applyColorMap(depth_normalized, self.colormap)
        
        return depth_colormap
    
    def process_rgb_for_display(self, rgb_array):
        """
        Prepare RGB frame for display (currently passthrough).
        
        Args:
            rgb_array: numpy array (H, W, 3), dtype uint8, BGR
        
        Returns:
            numpy array (H, W, 3), dtype uint8, BGR
        
        Note:
            Future: could resize, adjust brightness, etc.
        """
        # For MVP, just return as-is
        # Future enhancements: resize, adjust exposure, etc.
        return rgb_array
    
    def resize_frame(self, frame, target_width, target_height):
        """
        Resize frame to target dimensions.
        
        Args:
            frame: numpy array
            target_width: int
            target_height: int
        
        Returns:
            numpy array, resized
        """
        return cv2.resize(frame, (target_width, target_height))
    
    def set_colormap(self, colormap):
        """
        Change depth visualization colormap.
        
        Args:
            colormap: cv2 colormap constant (e.g., cv2.COLORMAP_JET)
        
        Available colormaps:
            - cv2.COLORMAP_JET (default)
            - cv2.COLORMAP_RAINBOW
            - cv2.COLORMAP_TURBO
            - cv2.COLORMAP_VIRIDIS
        """
        self.colormap = colormap
        logger.info(f"Colormap changed to {colormap}")
    

