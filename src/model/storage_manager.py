"""
Storage management for RGB-D frame pairs.
Handles file I/O, directory structure, and metadata.
"""

import os
import json
import numpy as np
import cv2
import logging
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


class StorageManager:
    """
    Manages storage of RGB-depth frame pairs.
    
    Responsibilities:
    - Save RGB images as PNG
    - Save depth arrays as NPY
    - Create session directories
    - Generate metadata files
    """
    
    def __init__(self):
        """Initialize storage manager"""
        logger.info("StorageManager initialized")
    
    def create_session_directory(self, base_dir):
        """
        Create timestamped session directory.
        
        Args:
            base_dir: str, base output directory
        
        Returns:
            str, path to created session directory
        
        Example:
            session_dir = storage.create_session_directory("data/recorded_sessions")
            # Returns: "data/recorded_sessions/session_20251110_015430"
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        session_name = f"session_{timestamp}"
        session_dir = os.path.join(base_dir, session_name)
        
        # Create subdirectories
        rgb_dir = os.path.join(session_dir, "rgb")
        depth_dir = os.path.join(session_dir, "depth")
        
        os.makedirs(rgb_dir, exist_ok=True)
        os.makedirs(depth_dir, exist_ok=True)
        
        logger.info(f"Created session directory: {session_dir}")
        return session_dir
    
    def save_frame_pair(self, frame_idx, rgb_array, depth_array, session_dir):
        """
        Save aligned RGB-depth frame pair.
        
        Args:
            frame_idx: int, frame index (0-based)
            rgb_array: numpy array (H, W, 3), uint8
            depth_array: numpy array (H, W), uint16
            session_dir: str, session directory path
        
        Returns:
            dict: paths to saved files
        
        Example:
            paths = storage.save_frame_pair(0, rgb, depth, "./session_001")
            print(paths['rgb'])    # "./session_001/rgb/frame_000000_rgb.png"
            print(paths['depth'])  # "./session_001/depth/frame_000000_depth.npy"
        """
        # Generate filenames
        rgb_filename = f"frame_{frame_idx:06d}_rgb.png"
        depth_filename = f"frame_{frame_idx:06d}_depth.npy"
        
        rgb_path = os.path.join(session_dir, "rgb", rgb_filename)
        depth_path = os.path.join(session_dir, "depth", depth_filename)
        
        # Save RGB as PNG
        cv2.imwrite(rgb_path, rgb_array)
        
        # Save depth as NPY (preserves uint16, millimeter precision)
        np.save(depth_path, depth_array)
        
        logger.debug(f"Saved frame {frame_idx}: RGB={rgb_filename}, Depth={depth_filename}")
        
        return {
            'rgb': rgb_path,
            'depth': depth_path
        }
    
    def save_metadata(self, session_dir, metadata):
        """
        Save session metadata as JSON.
        
        Args:
            session_dir: str, session directory
            metadata: dict, metadata to save
        
        Example:
            metadata = {
                'frame_count': 150,
                'camera_serial': '123456',
                'timestamp': '2025-11-10T01:54:30',
                'fps': 30
            }
            storage.save_metadata(session_dir, metadata)
        """
        metadata_path = os.path.join(session_dir, "metadata.json")
        
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        logger.info(f"Saved metadata to {metadata_path}")
