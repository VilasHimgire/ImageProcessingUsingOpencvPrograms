import cv2

image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

equilized_image = cv2.equalizeHist(image)

cv2.imshow('Original Image', image)

cv2.imshow('Equilized Image', equilized_image)

cv2.waitKey(0)
cv2.destroyAllWindows()

