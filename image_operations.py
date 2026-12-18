import cv2
import numpy as np

image_read = cv2.imread('input_image.jpeg') # Read the input image

# --------------------------------------------------------
# Resize Image
# --------------------------------------------------------

resized_image = cv2.resize(image_read, (100, 100))

cv2.imshow('Original Image', image_read)
cv2.imshow('Resized Image', resized_image)
cv2.waitKey(0)
cv2.destroyAllWindows()


# --------------------------------------------------------
# To Rotate image by 90 degrees clockwise
# --------------------------------------------------------

# height, width, channels = image_read.shape # Get the dimensions of the image

# center = (width // 2, height // 2) # Calculate the center of the image

# angle = 90 # Define the rotation angle in degrees +ve means clockwise and -ve means anti-clockwise

# m = cv2.getRotationMatrix2D(center, angle, 1.0) # Get the rotation matrix

# rotated_image = cv2.warpAffine(image_read, m, (width, height)) # Rotate the image using the rotation matrix

# cv2.imshow('Rotated Image', rotated_image) # Display the rotated image
# cv2.waitKey(0) # Wait for a key press to close the window


# --------------------------------------------------------
# To Crop image
# --------------------------------------------------------

x1, y1 = 10, 10 # Top-left corner coordinates of the cropping rectangle
x2, y2 = 150, 150 # Bottom-right corner coordinates of the cropping

cropped_image = image_read[y1:y2, x1:x2] # Crop the image using array slicing

cv2.imshow('Cropped Image', cropped_image) # Display the cropped image
cv2.waitKey(0)
cv2.destroyAllWindows() # Close all OpenCV windows


