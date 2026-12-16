import cv2
import numpy as np

image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

# # ------------------------------------------------
# # SIFT Key points
# # ------------------------------------------------

# sift_method = cv2.SIFT_create()

# keypoint, des = sift_method.detectAndCompute(image, None)

# sift_output = cv2.drawKeypoints(image, keypoint, None, flags=cv2.DrawMatchesFlags_DRAW_RICH_KEYPOINTS, color=(0, 0, 255))

# cv2.imshow('SIFT Keypoints', sift_output)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

# ------------------------------------------------
# ORB Key points 
# ------------------------------------------------

orb_method = cv2.ORB_create()

keypoint, des = orb_method.detectAndCompute(image, None)

orb_output = cv2.drawKeypoints(image, keypoint, None, flags=cv2.DrawMatchesFlags_DRAW_RICH_KEYPOINTS, color=(0, 0, 255))

cv2.imshow('ORB Keypoints', orb_output)

cv2.waitKey(0)
cv2.destroyAllWindows()