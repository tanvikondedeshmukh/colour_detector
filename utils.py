import cv2
import numpy as np

# Preset BGR color definitions
COLOR_PRESETS = {
    "yellow": [0, 255, 255],
    "blue": [255, 0, 0],
    "green": [0, 255, 0],
    "red": [0, 0, 255]
}

def get_limits(color_bgr, hue_offset=10):
    """Calculates lower and upper HSV thresholds for a given BGR color.
    
    Args:
        color_bgr (list or np.ndarray): BGR color array e.g. [0, 255, 255]
        hue_offset (int): Sensitivity offset for hue range (default: 10)
        
    Returns:
        tuple: (lower_limit, upper_limit) as numpy arrays in uint8 format
    """
    c = np.uint8([[color_bgr]])
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    hue = hsvC[0][0][0]

    # Calculate hue bounds clamped within OpenCV's [0, 179] range
    lower_hue = max(0, int(hue) - hue_offset)
    upper_hue = min(179, int(hue) + hue_offset)

    lower_limit = np.array([lower_hue, 100, 100], dtype=np.uint8)
    upper_limit = np.array([upper_hue, 255, 255], dtype=np.uint8)

    return lower_limit, upper_limit
