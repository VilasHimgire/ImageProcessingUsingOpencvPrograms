import cv2
import numpy as np

# Load video
cap = cv2.VideoCapture(r"..\input1.mp4")

# Read the first frame and convert to grayscale
ret, old_frame = cap.read()
old_gray = cv2.cvtColor(old_frame, cv2.COLOR_BGR2GRAY)

# Create color representation
hsv = np.zeros_like(old_frame)
hsv[..., 1] = 255  # Set full saturation for better visualization

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert to grayscale
    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Compute Dense Optical Flow using Farneback
    flow = cv2.calcOpticalFlowFarneback(old_gray, frame_gray, None, 0.5, 3, 15, 3, 5, 1.2, 0)

    # Convert flow to HSV representation
    mag, ang = cv2.cartToPolar(flow[..., 0], flow[..., 1])
    hsv[..., 0] = ang * 180 / np.pi / 2  # Hue represents direction
    hsv[..., 2] = cv2.normalize(mag, None, 0, 255, cv2.NORM_MINMAX)  # Value represents magnitude

    # Convert HSV to BGR for visualization
    bgr_flow = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    # Show result
    cv2.imshow(" Optical Flow (Farneback Alternative)", bgr_flow)

    # Update old frame
    old_gray = frame_gray.copy()

    if cv2.waitKey(1) & 0xFF == ord("q"):  # Press 'q' to exit
        break

cap.release()
cv2.destroyAllWindows()



