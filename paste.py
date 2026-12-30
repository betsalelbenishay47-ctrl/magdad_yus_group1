import cv2

cv2.namedWindow("po")
vc = cv2.VideoCapture(0)
#vc.set(3, 640)
#vc.set(4, 480)
if vc.isOpened(): # try to get the first frame
    rval, frame = vc.read()
else:
    rval = False
    print(9)

while rval:
    cv2.imshow("po", frame)
    rval, frame = vc.read()
    key = cv2.waitKey(20)
    if key == 27: # exit on ESC
        break

cv2.destroyWindow("po")
vc.release()
