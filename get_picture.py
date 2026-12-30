import cv2
import time

camera=cv2.VideoCapture(0)
time.sleep(1)
return_val, image=camera.read(0)
cv2.imshow("hhh", image)
cv2.waitKey(0)
cv2.imwrite("image9.png", image)
