import cv2
import numpy as np

image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

gamma_value = 2.0

gamma_corrected_image = np.array(255 * (image / 255) ** gamma_value, dtype='uint8')

# gamma_corrected_image = cv2.pow(image / 255, gamma_value) * 255

cv2.imshow('Original Image', image)
cv2.imshow('Gamma Corrected Image', gamma_corrected_image)

cv2.waitKey(0)
cv2.destroyAllWindows()