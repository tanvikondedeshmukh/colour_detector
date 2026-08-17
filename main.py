import cv2
import numpy as np
from PIL import Image
from utils import get_limits, COLOR_PRESETS

def run_color_detector(target_color="yellow"):
    """Runs live webcam color detection for specified target color."""
    color_bgr = COLOR_PRESETS.get(target_color.lower(), COLOR_PRESETS["yellow"])
    
    # Pre-compute HSV limits outside the main frame loop for optimal performance
    lower_limit, upper_limit = get_limits(color_bgr)

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[ERROR] Could not open webcam stream.")
        return

    print(f"[INFO] Starting Color Detection for target color: '{target_color.upper()}'.")
    print("[INFO] Press 'q' to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Failed to read frame from webcam.")
            break

        # Convert image from BGR to HSV color space
        hsv_image = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Create binary mask for target color range
        mask = cv2.inRange(hsv_image, lower_limit, upper_limit)

        # Detect bounding box using PIL
        mask_pil = Image.fromarray(mask)
        bbox = mask_pil.getbbox()

        if bbox is not None:
            x1, y1, x2, y2 = bbox
            # Draw green bounding rectangle around detected object
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 5)
            cv2.putText(
                frame,
                f"Target: {target_color.capitalize()}",
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        # Display window
        cv2.imshow("Real-Time Color Object Detector", frame)

        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_color_detector(target_color="yellow")
