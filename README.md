# Real-Time Color Object Detector

An OpenCV-based Python computer vision application that detects colored objects in real time using a live webcam feed, converts frame color spaces to HSV, and draws dynamic bounding boxes around detected regions.

---

## Features

- **HSV Color Space Segmentation**: Uses HSV range thresholding for robust object detection under varying light conditions.
- **Dynamic Bounding Box**: Uses Pillow (`PIL.Image.getbbox`) to compute tight bounding boxes around targeted color masks.
- **Optimized Performance**: HSV range limits are pre-computed outside the main loop to maximize frame rates.
- **Modular Utility Functions**: Easily extendable to detect red, green, blue, yellow, or custom BGR colors.

---

## Repository Structure

```text
realtime-color-detector/
│
├── .gitignore          # Git ignore rules for Python artifacts
├── main.py             # Main execution script and video stream loop
├── utils.py            # HSV threshold computation & color preset constants
├── requirements.txt    # Required dependencies
└── README.md           # Project documentation
```

---

## Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/realtime-color-detector.git
   cd realtime-color-detector
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run

Execute the main script to start live detection:
```bash
python main.py
```

- Target color can be changed in `main.py` (e.g., `"yellow"`, `"blue"`, `"green"`, or `"red"`).
- Press **`q`** to close the window and terminate the application.
