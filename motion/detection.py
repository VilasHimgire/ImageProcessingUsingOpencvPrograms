import cv2
import numpy as np

# Open the video file
cap = cv2.VideoCapture('video.mp4')

# Initialize the background frame (first frame)
bgframe = None

while True:
    success, img = cap.read()

    if success:
        # Resize frame while keeping aspect ratio
        img = cv2.resize(img, (600, 500))

        # Convert the frame to grayscale for easier processing
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Apply Gaussian blur to reduce noise and smooth the image
        gray = cv2.GaussianBlur(gray, (21, 21), 0)

        # Set the first frame as background reference
        if bgframe is None:
            bgframe = gray.copy()
            continue  # Skip processing for the first frame

        # Compute absolute difference between the background frame and the current frame
        frameDelta = cv2.absdiff(bgframe, gray)

        # Apply threshold to create a binary image (motion areas are white)
        _, thresh = cv2.threshold(frameDelta, 10, 255, cv2.THRESH_BINARY)

        # Dilate the thresholded image to fill in small holes
        thresh = cv2.dilate(thresh, None, iterations=2)

        # Find contours from the thresholded image
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        for contour in contours:
            area = cv2.contourArea(contour)

            # Filter out small and extremely large contours
            if 1500 < area < 50000:
                x, y, w, h = cv2.boundingRect(contour)

                # Draw a rectangle around detected motion
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

                # Display motion detection label
                cv2.putText(img, 'MOTION DETECTED', (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        # Update background frame dynamically (use weighted average to adapt)
        bgframe = cv2.addWeighted(bgframe, 0.8, gray, 0.2, 0)

        # Display the processed frames
        cv2.imshow('Original Video', thresh)
        cv2.imshow('Motion Detected Video', img)

        # Exit when 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break

# Release video capture object and close windows
cap.release()
cv2.destroyAllWindows()




# Ixu+Iyv+It​=0

# Ix and 𝐼𝑦 are spatial image gradients.

# It-is the temporal image gradient.

# u and v  are the optical flow components (motion in x and y directions).





