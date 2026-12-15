import cv2
import numpy as np

image1 = np.zeros((300, 300), dtype=np.uint8)
cv2.rectangle(image1, (50, 50), (250, 250), 255, -1) # Draw a white rectangle

image2 = np.zeros((300, 300), dtype=np.uint8)
cv2.circle(image2, (150, 150), 100, 255, -1) # Draw a white circle

# Perform bitwise operations
bitwise_and_output = cv2.bitwise_and(image1, image2)

bitwise_or_output = cv2.bitwise_or(image1, image2)

bitwise_xor_output = cv2.bitwise_xor(image1, image2)

bitwise_not_output_image1 = cv2.bitwise_not(image1) # Invert the colors of image1
bitwise_not_output_image2 = cv2.bitwise_not(image2) # Invert the colors of image2

# cv2.imshow('Image1', image1)
# cv2.imshow('Image2', image2)

cv2.imshow('Bitwise AND Output', bitwise_and_output)
cv2.imshow('Bitwise OR Output', bitwise_or_output)
cv2.imshow('Bitwise XOR Output', bitwise_xor_output)

cv2.imshow('Bitwise NOT Output Image1', bitwise_not_output_image1)
cv2.imshow('Bitwise NOT Output Image2', bitwise_not_output_image2)


cv2.waitKey(0)
cv2.destroyAllWindows()


