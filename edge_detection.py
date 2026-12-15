import cv2
import numpy as np

image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

# # -----------------------------------------------------------------------
# # Edge Detection using Sobel
# # -----------------------------------------------------------------------

# sobel_x = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=5)
# sobel_y = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=5)

# sobel_output = cv2.bitwise_or(sobel_x, sobel_y)

# cv2.imshow('Original Image', image)
# cv2.imshow('Sobel Output', sobel_output)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # -----------------------------------------------------------------------
# # Prewitt Operator
# # -----------------------------------------------------------------------

# kernel1_x = np.array([[1,1,1], [0,0,0], [-1,-1,-1]], dtype=np.float32)
# kernel2_y = np.array([[1,0,-1], [1,0,-1], [1,0,-1]], dtype=np.float32)

# prewitt_x = cv2.filter2D(image, -1, kernel1_x)
# prewitt_y = cv2.filter2D(image, -1, kernel2_y)

# prewitt_output = cv2.bitwise_or(prewitt_x, prewitt_y)

# cv2.imshow('Original Image', image)
# cv2.imshow('Prewitt Output', prewitt_output)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

# -----------------------------------------------------------------------
# Roberts Operator
# -----------------------------------------------------------------------

roberts_x = np.array([[1,0], [-1,0]], dtype=np.float32)
roberts_y = np.array([[0,1], [0,-1]], dtype=np.float32)

roberts_x_output = cv2.filter2D(image, -1, roberts_x)
roberts_y_output = cv2.filter2D(image, -1, roberts_y)

roberts_output = cv2.bitwise_or(roberts_x_output, roberts_y_output)

cv2.imshow('Original Image', image)
cv2.imshow('Roberts Output', roberts_output)

cv2.waitKey(0)
cv2.destroyAllWindows()