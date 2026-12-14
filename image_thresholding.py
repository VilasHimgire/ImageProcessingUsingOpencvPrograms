import cv2

image_read = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE) # Read the image in grayscale mode


# -----------------------------------------------------------------
# Simple Thresholding
# -----------------------------------------------------------------

# threshold_value = 127 # Define the threshold value

# _, binary_image = cv2.threshold(image_read, threshold_value, 255, cv2.THRESH_BINARY)

# cv2.imshow('Binary Image', binary_image)

# cv2.waitKey(0)

# cv2.destroyAllWindows()


# -----------------------------------------------------------------
# Adaptive Thresholding
# -----------------------------------------------------------------

# binary_image = cv2.adaptiveThreshold(image_read, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2) # Apply adaptive thresholding

# cv2.imshow('Adaptive Thresholding', binary_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# -----------------------------------------------------------------
# OTSU Thresholding
# -----------------------------------------------------------------

_, binary_image = cv2.threshold(image_read, 0, 255, cv2.THRESH_OTSU) # Apply OTSU thresholding

cv2.imshow('OTSU Thresholding', binary_image)

cv2.waitKey(0)
cv2.destroyAllWindows()

