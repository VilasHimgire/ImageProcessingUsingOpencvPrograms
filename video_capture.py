import cv2 

import os

if not os.path.exists('video_frames'):
    os.mkdir('video_frames')

# cap = cv2.VideoCapture('input1.mp4') # Saved video file
# cap = cv2.VideoCapture(0) # Inbuilt camera access
cap = cv2.VideoCapture(1, cv2.CAP_DSHOW) # Webcam access
# cap = cv2.VideoCapture('rtsp://path/to/your/rtsp/stream') # RTSP stream access

if not cap.isOpened():
    print('Error', 'Could not open camera')
    exit()

count = 1
while True:
    ret, frame = cap.read()

    if not ret:
        break

    cv2.imshow('image', frame)

    # cv2.imwrite(f'video_frames/frame_{count}.png', frame)
    # count += 1

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


# ----------------------------------------------------------------------------------------------
# Create MP4 file
# ----------------------------------------------------------------------------------------------


# import cv2 

# cap = cv2.VideoCapture('input1.mp4') # Saved video file

# out_fourcee = cv2.VideoWriter.fourcc(*'mp4v')
# out = cv2.VideoWriter('output.mp4', out_fourcee, 30.0, (300, 300))

# if not cap.isOpened():
#     print('Error', 'Could not open camera')
#     exit()

# count = 1
# while True:
#     ret, frame = cap.read()

#     if not ret:
#         break

#     if count % 10 == 0:
#         cv2.imshow('image', frame)

#         out.write(frame)

#         if cv2.waitKey(1) & 0xFF == ord('q'):
#             break
#     count += 1

# cap.release()
# out.release()
# cv2.destroyAllWindows()