import cv2
import numpy as np

image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

# # ------------------------------------------------------------------------
# # Gaussian Blur Filter
# # ------------------------------------------------------------------------

# gaussian_output = cv2.GaussianBlur(image, (5, 5), 0)

# cv2.imshow('Original Image', image)
# cv2.imshow('Gaussian Filtered Image', gaussian_output)

# # ------------------------------------------------------------------------
# # Median Blur Filter
# # ------------------------------------------------------------------------

# median_output = cv2.medianBlur(image, 5)

# cv2.imshow('Original Image', image)
# cv2.imshow('Median Filtered Image', median_output)

# ------------------------------------------------------------------------
# Bilateral Filter
# ------------------------------------------------------------------------

bilateral_filtered_output = cv2.bilateralFilter(image, 9, 75, 75)

cv2.imshow('Original Image', image)
cv2.imshow('Bilateral filtered Image', bilateral_filtered_output)

cv2.waitKey(0)
cv2.destroyAllWindows()