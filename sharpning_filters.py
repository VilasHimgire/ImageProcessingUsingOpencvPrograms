import cv2
import numpy as np

image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

# # ----------------------------------------------------------
# # Laplacian Filter (Sharpening Filter)
# # ----------------------------------------------------------

# laplacian_output = cv2.Laplacian(image, cv2.CV_64F)
# laplacian_output = np.uint8(np.absolute(laplacian_output))

# cv2.imshow('Original Image', image)
# cv2.imshow('Laplacian Filtered Image', laplacian_output)

# ----------------------------------------------------------
# Unsharp Masking Filter
# ----------------------------------------------------------

gaussian_output = cv2.GaussianBlur(image, (9, 9), 10)
unsharp_masking_output = cv2.addWeighted(image, 1.5, gaussian_output, -0.5, 0)

cv2.imshow('Original Image', image)
cv2.imshow('Unsharp Masking Filtered Image', unsharp_masking_output)
0
cv2.waitKey(0)
cv2.destroyAllWindows()