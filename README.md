# 🔬 Automated Cell Counter

An image-processing application designed to detect and count cells in microscopy images using Python and OpenCV.

## Overview

The Automated Cell Counter processes uploaded microscopy images and identifies cell-like objects using classical image-processing techniques.

The application provides a visual comparison between the original microscopy image and the detected objects.

## Features

- Upload microscopy images (JPG, JPEG, PNG)
- Convert images to grayscale
- Apply Gaussian blur for noise reduction
- Perform Otsu thresholding
- Remove small noise using morphological opening
- Detect contours and count qualifying objects
- Adjust minimum cell area and noise reduction settings
- View intermediate image-processing stages

## Technologies Used

- Python
- OpenCV
- NumPy
- Streamlit
- Matplotlib

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd automated-cell-counter
```

Install dependencies:

```bash
py -m pip install streamlit opencv-python numpy matplotlib
```

Run the application:

```bash
py -m streamlit run app.py
```

## How It Works

1. Upload a microscopy image.
2. Convert the image into grayscale.
3. Apply Gaussian filtering.
4. Use Otsu thresholding to separate foreground objects from the background.
5. Apply morphological opening to reduce noise.
6. Detect contours and filter them by minimum area.
7. Display the detected objects and total count.

## Project Status

Initial working version. Future improvements may include watershed-based separation of overlapping cells, cell size analysis, and detection accuracy evaluation.

## Disclaimer

This project is an educational biomedical image-processing prototype. Its output is not intended for clinical diagnosis or validated laboratory cell counting.
