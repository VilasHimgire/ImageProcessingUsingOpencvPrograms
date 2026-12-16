import cv2

image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

clahe = cv2.createCLAHE(clipLimit=2, tileGridSize=(8, 8))

contrast_adjusted_image = clahe.apply(image)

cv2.imshow('Original Image', image)
cv2.imshow('Contrast Adjusted Image', contrast_adjusted_image)

cv2.waitKey(0)
cv2.destroyAllWindows()