#!/usr/bin/env python3
"""
Utility script to list connected Intel RealSense devices.
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path


def configure_logging(verbose: bool) -> None:
    """Configure logging for the script."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    )


def ensure_project_on_path() -> None:
    """Append the project root and `src` directory to `sys.path` if needed."""
    project_root = Path(__file__).resolve().parents[1]
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    src_path = project_root / "src"
    if str(src_path) not in sys.path:
        sys.path.insert(0, str(src_path))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="List connected Intel RealSense devices."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output device information as JSON.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging output.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    configure_logging(args.verbose)
    ensure_project_on_path()

    try:
        from src.hardware.camera_manager import CameraManager
    except ImportError as exc:
        logging.error("Failed to import CameraManager: %s", exc)
        return 1

    manager = CameraManager()
    devices = manager.enumerate_devices()

    if args.json:
        print(json.dumps(devices, indent=2))
    else:
        if not devices:
            print("No Intel RealSense devices detected.")
        else:
            print(f"Found {len(devices)} device(s):")
            for idx, device in enumerate(devices, start=1):
                name = device.get("name", "Unknown")
                serial = device.get("serial", "N/A")
                firmware = device.get("firmware", "N/A")
                product_id = device.get("product_id", "N/A")
                print(
                    f"{idx}. Name: {name}, Serial: {serial}, "
                    f"Firmware: {firmware}, Product ID: {product_id}"
                )

    return 0

if __name__ == "__main__":
    sys.exit(main())


