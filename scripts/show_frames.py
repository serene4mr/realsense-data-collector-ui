#!/usr/bin/env python3

"""
Visualize RGB and depth frames from a connected RealSense camera.
"""

import argparse
import logging
import sys
from pathlib import Path
from typing import Optional

import cv2
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.hardware.camera_manager import CameraManager
from src.hardware.exceptions import CameraConnectionError, FrameCaptureError
from src.hardware.frame_capture import FrameCapturer


logger = logging.getLogger(__name__)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--device-index",
        type=int,
        default=0,
        help="Index of the RealSense device to use (default: 0)",
    )
    parser.add_argument(
        "--depth-alpha",
        type=float,
        default=0.03,
        help="Scaling factor for depth visualization (default: 0.03)",
    )
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"],
        help="Logging verbosity (default: INFO)",
    )
    return parser.parse_args()


def configure_logging(level: str) -> None:
    logging.basicConfig(
        level=getattr(logging, level),
        format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    )


def render_depth_image(depth_array: np.ndarray, alpha: float) -> np.ndarray:
    """
    Convert a uint16 depth frame into a colorized visualization for display.
    """
    depth_8u = cv2.convertScaleAbs(depth_array, alpha=alpha)
    depth_color = cv2.applyColorMap(depth_8u, cv2.COLORMAP_JET)
    return depth_color


def main() -> int:
    args = parse_args()
    configure_logging(args.log_level)

    camera_manager = CameraManager()

    try:
        camera_manager.connect(device_index=args.device_index)
    except CameraConnectionError as exc:
        logger.error("Failed to connect to RealSense device: %s", exc)
        return 1

    capturer: Optional[FrameCapturer] = None
    try:
        capturer = FrameCapturer(camera_manager)
        depth_scale = capturer.get_depth_scale()
        logger.info("Depth scale: %.6f", depth_scale)

        while True:
            try:
                rgb_frame, depth_frame = capturer.capture_frame()
            except FrameCaptureError as exc:
                logger.error("Frame capture failed: %s", exc)
                break

            depth_viz = render_depth_image(depth_frame, alpha=args.depth_alpha)

            cv2.imshow("RealSense RGB", rgb_frame)
            cv2.imshow("RealSense Depth", depth_viz)

            key = cv2.waitKey(1) & 0xFF
            if key in (27, ord("q")):
                logger.info("Exit requested by user input")
                break

    finally:
        if capturer:
            logger.info("Captured %d frame(s)", capturer.get_frame_count())
        camera_manager.disconnect()
        cv2.destroyAllWindows()

    return 0


if __name__ == "__main__":
    sys.exit(main())

