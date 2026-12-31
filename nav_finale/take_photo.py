import cv2
import time


import driving
car = driving.Vehicle()

car.backward_distance(1)


cap = cv2.VideoCapture(0)
time.sleep(1)
ret, frame = cap.read()
ret, frame = cap.read()
ret, frame = cap.read()
ret, frame = cap.read()
ret, frame = cap.read()
ret, frame = cap.read()
if ret:
    cv2.imwrite("test_photo.png", frame)
cap.release()