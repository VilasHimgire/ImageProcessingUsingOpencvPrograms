import os
import cv2
from PIL import  Image
import numpy as np
if not os.path.exists("masks"):
    os.mkdir("masks")
if not os.path.exists(".\masks\normal"):
    os.mkdir("masks/normal")

# creating normal mask images from annotation
for root, dirs, files in os.walk(r".\masks\normal"):
    for filename in files:
        print(filename)
        img = np.asarray(Image.open(r'.\masks\normal/'+filename))
        img4 = np.zeros((img.shape[0],img.shape[1]))
        print(img4.shape)
        cv2.imwrite(r'.\masks\normal/{}'.format(filename),img4)
