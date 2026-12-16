import cv2
import numpy as np

image = cv2.imread('input_image2.png', cv2.IMREAD_GRAYSCALE)

# # -----------------------------------------------------------------------
# # Canny Edge Detection
# # -----------------------------------------------------------------------

# canny_output = cv2.Canny(image, threshold1=50, threshold2=150)

# cv2.imshow('Original Image', image)
# cv2.imshow('Canny Output', canny_output)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

# -----------------------------------------------------------------------
# Canny Edge Detection
# -----------------------------------------------------------------------

canny_output = cv2.Canny(image, threshold1=50, threshold2=150)

lines = cv2.HoughLines(image, 1, np.pi/180, 200)

bgr_image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

if lines is not None:

    for line in lines:
        rho, theta = line[0]

        a, b = np.sin(theta), np.cos(theta)
        
        x0, y0 = a*rho, b*rho

        x1, y1 = int(x0+1000*(-b)), int(y0+1000*(a))

        x2, y2 = int(x0-1000*(-b)), int(y0-1000*(a))

        cv2.line(bgr_image, (x1, y1), (x2, y2), (0, 0, 255), 2)

cv2.imshow('Original Image', image)
cv2.imshow('Canny Output', canny_output)

cv2.waitKey(0)
cv2.destroyAllWindows()