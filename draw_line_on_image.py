import cv2
import numpy as np

image = np.zeros((500, 500, 3), dtype=np.uint8) # Create a black image of size 500x500

# --------------------------------------------------------
# Draw a green line on the image
# --------------------------------------------------------

# # start_x, start_y = 50, 50 # Starting point of the line
# # end_x, end_y = 450, 450 # Ending point of the line

# start_x, start_y = 0, image.shape[0]//2 # Starting point of the line
# end_x, end_y = 500, image.shape[0]//2 # Ending point of the line

# cv2.line(image, (start_x, start_y), (end_x, end_y), color=(0, 255, 0), thickness=5) # Draw a green line with thickness of 5 pixels

# cv2.imshow('Image with green line', image) # Display the image with green line
# cv2.waitKey(0) 
# cv2.destroyAllWindows()


# --------------------------------------------------------
# Draw a green colored rectangle on the image
# --------------------------------------------------------

# start_x, start_y = 100, 150 # Top-left corner of the rectangle
# end_x, end_y = 400, 350 # Bottom-right corner of the rectangle

# cv2.rectangle(image, (start_x, start_y), (end_x, end_y), color=(0, 0, 255), thickness=5) # Draw a red rectangle with thickness of 5 pixels

# cv2.imshow('Image with red rectangle', image) 
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# --------------------------------------------------------
# Draw a green colored circle on the image
# --------------------------------------------------------

# center_x, center_y = 250, 250 # Center of the circle
# radius = 150 # Radius of the circle

# cv2.circle(image, (center_x, center_y), radius=radius, color=(255, 0, 0), thickness=5) # Draw a red rectangle with thickness of 5 pixels

# cv2.imshow('Image with blue circle', image) 
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# --------------------------------------------------------
# Draw a polygon on the image
# --------------------------------------------------------

points = np.array([[10, 5], [20, 30], [70, 20], [50, 10]], np.int32) # Define the points of the polygon
points = points.reshape((-1, 1, 2)) # Reshape the points to the required format for cv2.polylines

cv2.polylines(image, [points], isClosed=True, color=(0, 255, 255), thickness=5) # Draw a green polygon with thickness of 5 pixels

cv2.imshow('Image with polygon', image) 
cv2.waitKey(0)
cv2.destroyAllWindows()


# --------------------------------------------------------
# Print a text on the image
# --------------------------------------------------------

# txt = 'Vilas Himgire'
# font_name = cv2.FONT_HERSHEY_COMPLEX
# position = (50, 250) # Position of the text on the image
# font_scale = 2
# color = (0, 0, 255) # Red color in BGR format
# thickness = 2

# cv2.putText(image, text=txt, org=position, fontFace=font_name, fontScale=font_scale, color=color, thickness=thickness) # Print the text on the image

# cv2.imshow('Image with text', image) 
# cv2.waitKey(0)
# cv2.destroyAllWindows()