import cv2
import numpy as np

image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

# -----------------------------------------------------------------------
# Fast Feature Detector
# -----------------------------------------------------------------------

# gray = np.float32(image)

# harris_corner = cv2.cornerHarris(gray, blockSize=2, ksize=3, k=0.04)

# bgr_image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

# bgr_image[harris_corner > 0.01 * harris_corner.max()] = [0, 0, 255]

# cv2.imshow('Harris Corner Detection Output', bgr_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

# -----------------------------------------------------------------------
# Fast Feature Detector
# -----------------------------------------------------------------------

fast = cv2.FastFeatureDetector_create()

keypoint = fast.detect(image, None)

bgr_image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

fast_detector_output = cv2.drawKeypoints(bgr_image, keypoint, None, color=(0, 0, 255))



cv2.imshow('Fast Detector Output', fast_detector_output)

cv2.waitKey(0)
cv2.destroyAllWindows()
