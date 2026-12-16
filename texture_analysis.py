# # ---------------------------------------------------------
# # Gabor Filter
# # ---------------------------------------------------------

# import cv2
# import numpy as np

# image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

# ksize = 31
# sigma = 5.0
# theta = np.pi/4
# lambd = 10
# gamma = 0.5
# psi = 0

# gabor_kernel = cv2.getGaborKernel((ksize, ksize), sigma, theta, lambd, gamma, psi, ktype=cv2.CV_32F)

# filtered_image = cv2.filter2D(image, cv2.CV_8UC3, gabor_kernel)

# cv2.imshow('Filter Image using Gabor', filtered_image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# ---------------------------------------------------------
# Local binary pattern
# ---------------------------------------------------------

import cv2
import numpy as np
from skimage.feature import local_binary_pattern

image = cv2.imread('input_image.jpeg', cv2.IMREAD_GRAYSCALE)

radius = 3
n_points = 8 * radius

local_binary_pattern_image = local_binary_pattern(image, radius, n_points, method='uniform')

cv2.imshow('Local Binary Pattern Image', local_binary_pattern_image)

cv2.waitKey(0)
cv2.destroyAllWindows()