import cv2
import numpy as np

image_read = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

# ----------------------------------------------------------
# Find Contour Points
# ----------------------------------------------------------

_, binary_image = cv2.threshold(image_read, 127, 255, cv2.THRESH_BINARY)

find_contour_image, hierarchy = cv2.findContours(binary_image, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

# print(find_contour_image)

image_read = cv2.imread('input_image.jpeg', cv2.IMREAD_COLOR)

cv2.drawContours(image_read, find_contour_image, -1, (0, 0, 255), 2)

cv2.imshow('Contour Analysis', image_read)

cv2.waitKey(0)
cv2.destroyAllWindows()
