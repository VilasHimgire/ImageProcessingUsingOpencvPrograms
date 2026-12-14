import cv2
import numpy as np

image_read = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

# # ----------------------------------------------------------
# # Dilated Image
# # ----------------------------------------------------------

# _, binary_image = cv2.threshold(image_read, 127, 255, cv2.THRESH_BINARY)

# kernels = np.ones((5, 5), np.uint8) # Define a kernel for morphological operations

# dilated_image = cv2.dilate(binary_image, kernels, iterations=1)

# cv2.imshow('Dilated Image', dilated_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# # ----------------------------------------------------------
# # Eroded Image
# # ----------------------------------------------------------

# _, binary_image = cv2.threshold(image_read, 127, 255, cv2.THRESH_BINARY)

# kernels = np.ones((5, 5), np.uint8) # Define a kernel for morphological operations

# eroded_image = cv2.erode(binary_image, kernels, iterations=1)

# cv2.imshow('Eroded Image', eroded_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# # ----------------------------------------------------------
# # Eroded Image
# # ----------------------------------------------------------

# _, binary_image = cv2.threshold(image_read, 127, 255, cv2.THRESH_BINARY)

# kernels = np.ones((5, 5), np.uint8) # Define a kernel for morphological operations

# eroded_image = cv2.erode(binary_image, kernels, iterations=1)

# cv2.imshow('Eroded Image', eroded_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# # ----------------------------------------------------------
# # Morph Open
# # ----------------------------------------------------------

# _, binary_image = cv2.threshold(image_read, 127, 255, cv2.THRESH_BINARY)

# kernels = np.ones((5, 5), np.uint8) # Define a kernel for morphological operations

# morph_open_image = cv2.morphologyEx(binary_image, cv2.MORPH_OPEN, kernels)

# cv2.imshow('morph open Image', morph_open_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# # ----------------------------------------------------------
# # Morph Close
# # ----------------------------------------------------------

# _, binary_image = cv2.threshold(image_read, 127, 255, cv2.THRESH_BINARY)

# kernels = np.ones((5, 5), np.uint8) # Define a kernel for morphological operations

# morph_close_image = cv2.morphologyEx(binary_image, cv2.MORPH_CLOSE, kernels)

# cv2.imshow('morph close Image', morph_close_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# ----------------------------------------------------------
# Morph Gradient
# ----------------------------------------------------------

_, binary_image = cv2.threshold(image_read, 127, 255, cv2.THRESH_BINARY)

kernels = np.ones((5, 5), np.uint8) # Define a kernel for morphological operations

morph_gradient_image = cv2.morphologyEx(binary_image, cv2.MORPH_GRADIENT, kernels)

cv2.imshow('morph gradient Image', morph_gradient_image)

cv2.waitKey(0)
cv2.destroyAllWindows()