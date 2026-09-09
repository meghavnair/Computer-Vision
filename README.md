# Computer Vision

A collection of Computer Vision laboratory programs implemented using **Python, OpenCV, NumPy, and Matplotlib**.

## Programs

### 1. Normalization — Contrast Stretching

**Folder:** `normalization/`

**File:** `contrast_stretching.py`

This program enhances the contrast of a grayscale image by linearly stretching its pixel intensity range to **0–255**.

**Concepts covered:**
- Grayscale image processing
- Minimum and maximum pixel intensity
- Contrast stretching
- Intensity normalization

---

### 2. Histogram

**Folder:** `histogram/`

**File:** `histogram.py`

This program calculates and displays the grayscale histogram of an image using OpenCV and Matplotlib.

The histogram shows the distribution of pixel intensities from **0 to 255**.

**Concepts covered:**
- Grayscale images
- Pixel intensity distribution
- Histogram calculation using `cv.calcHist()`
- Histogram visualization

---

### 3. Nearest-Neighbor Interpolation

**Folder:** `interpolation_nearest/`

**File:** `nearest_neighbor.py`

This program resizes an image using **nearest-neighbor interpolation**.

It demonstrates different resizing operations, including maintaining the aspect ratio, resizing to a fixed size, using scale factors, and enlarging an already resized image.

**Concepts covered:**
- Image resizing
- Nearest-neighbor interpolation
- Fixed output dimensions
- Scaling using `fx` and `fy`
- Aspect ratio

---

### 4. Bilinear Interpolation

**Folder:** `interpolation_linear/`

**File:** `bilinear_interpolation.py`

This program resizes an image using **bilinear interpolation**.

It demonstrates the same types of resizing operations as the nearest-neighbor program, allowing the effects of the two interpolation methods to be compared.

**Concepts covered:**
- Image resizing
- Bilinear interpolation
- Fixed output dimensions
- Scaling using `fx` and `fy`
- Aspect ratio

---

### 5. Noise and Filtering

**Folder:** `filtering/`

**File:** `noise_and_filtering.py`

This program adds **additive Gaussian noise** to an image and applies Mean and Box filters to reduce the noise.

The filters are tested with three different kernel sizes:

- 3 × 3
- 5 × 5
- 7 × 7

**Concepts covered:**
- Additive Gaussian noise
- Image denoising
- Mean filtering
- Box filtering
- Effect of filter/kernel size

---

### 6. Translation

**Folder:** `translation/`

**File:** `image_translation.py`

This program demonstrates **image translation using an affine transformation**.

The image is shifted horizontally and vertically using translation matrices. It also demonstrates how using a smaller output canvas can clip part of the translated image.

**Concepts covered:**
- Geometric transformation
- Image translation
- Affine transformation
- Translation matrix
- `cv.warpAffine()`

---

### 7. Rotation

**Folder:** `rotation/`

**File:** `image_rotation.py`

This program demonstrates image rotation around the center of the image using OpenCV's rotation matrix.

It performs:
- 90° rotation with scale 1
- 45° rotation with scale 1
- 90° rotation with scale 0.5

**Concepts covered:**
- Image rotation
- Rotation matrix
- Rotation around image center
- Scaling during rotation
- Affine transformation

---

## Project Structure

```text
Computer-Vision/
│
├── normalization/
│   └── contrast_stretching.py
│
├── histogram/
│   └── histogram.py
│
├── interpolation_nearest/
│   └── nearest_neighbor.py
│
├── interpolation_linear/
│   └── bilinear_interpolation.py
│
├── filtering/
│   └── noise_and_filtering.py
│
├── translation/
│   └── image_translation.py
│
├── rotation/
│   └── image_rotation.py
│
└── README.md
```

## Requirements

Make sure Python is installed. Install the required libraries using:

```bash
pip install opencv-python numpy matplotlib
```

## How to Run

Open the project folder in VS Code and run any Python program from its respective folder.

For example:

```bash
python normalization/contrast_stretching.py
```

Make sure the input image used by a program is available in the correct folder or update the image filename/path in the code.

## Technologies Used

- **Python**
- **OpenCV**
- **NumPy**
- **Matplotlib**

## Topics Covered

- Image normalization and contrast stretching
- Histogram analysis
- Image interpolation
- Image resizing
- Additive noise
- Image filtering
- Image translation
- Image rotation
- Affine transformations
