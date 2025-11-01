# Soil Particle Rotation Calculation

A Python script for analyzing the orientation angles of soil particles from image data using computer vision techniques.

## Installation

1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`

## Usage

1. Place your input image in the `data/` directory (e.g., `data/input-sample.tif`).
2. Run the script: `python src/code.py`
3. View the processed image and histogram in the `results/` directory.

## Features

- Detects particle contours in .tif images
- Calculates rotation angles using Principal Component Analysis (PCA)
- Generates a histogram of particle orientations
- Visualizes contours and principal axes on the image

## Requirements

- Python 3.7+
- OpenCV
- NumPy
- Matplotlib