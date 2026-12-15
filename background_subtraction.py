# # ----------------------------------------------------------------------------------------------
# # Background subtraction using MOG2 algorithm
# # ----------------------------------------------------------------------------------------------

# import cv2 

# cap = cv2.VideoCapture('input1.mp4') # Saved video file
# mog2 = cv2.createBackgroundSubtractorMOG2()

# if not cap.isOpened():
#     print('Error', 'Could not open camera')
#     exit()

# while True:
#     ret, frame = cap.read()

#     if not ret:
#         break

#     fg_output = mog2.apply(frame)

#     cv2.imshow('Background Subtraction using MOG2', fg_output)
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()


# ----------------------------------------------------------------------------------------------
# Background subtraction using KNN algorithm
# ----------------------------------------------------------------------------------------------

import cv2 

cap = cv2.VideoCapture('input1.mp4') # Saved video file
knn = cv2.createBackgroundSubtractorKNN()

if not cap.isOpened():
    print('Error', 'Could not open camera')
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        break

    fg_output = knn.apply(frame)

    cv2.imshow('Background Subtraction using KNN', fg_output)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()