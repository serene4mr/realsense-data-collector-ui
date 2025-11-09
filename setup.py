from pathlib import Path

from setuptools import find_packages, setup


BASE_DIR = Path(__file__).parent
README = (BASE_DIR / "README.md").read_text(encoding="utf-8")


setup(
    name="realsense-data-collector",
    version="0.1.0",
    description="Utilities for collecting datasets with Intel RealSense sensors.",
    long_description=README,
    long_description_content_type="text/markdown",
    author="Serene",
    license="MIT",
    url="https://github.com/serene/realsense-data-collector",
    package_dir={"": "src"},
    packages=find_packages("src"),
    include_package_data=True,
    python_requires=">=3.10",
    install_requires=[
        "pyrealsense2==2.54.2.5684",
        "numpy>=1.21.0,<2.0.0",
        "opencv-python>=4.5.3,<5.0.0",
        "Pillow>=10.0.0,<11.0.0",
        "PyQt5>=5.15.0,<6.0.0",
        "PyQt5-sip>=12.9.0",
    ],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Image Processing",
        "Topic :: Multimedia :: Video :: Capture",
    ],
)
