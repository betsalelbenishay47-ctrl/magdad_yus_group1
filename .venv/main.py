from ultralytics import YOLO
import cv2
import math
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt
from detect_angle import *
import copy


def pass_only_black_color(img):
    image = np.copy(img)

    # Convert Image to Image HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Defining lower and upper bound HSV values
    lower = np.array([0, 0, 0])
    upper = np.array([360,255,50])
    # Get green color
    green = np.uint8([[[255, 0, 0]]])


    # Defining mask for detecting color
    mask = cv2.inRange(hsv, lower, upper)
    # Display Image and Mask

    return mask

def detect_front(image):
    image_filter = pass_only_black_color(image)
    contours, _ = cv2.findContours(image_filter, cv2.RETR_TREE,
                                   cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours:
        area = cv2.contourArea(cnt)

        # Shortlisting the regions based on there area.
        if area > 1000:
            return True

    return False


class Laptop():
    def __init__(self,x, y, x1_rect, x2_rect ,image = [], x_real_cm=0, y_real_cm=0):
        self.x = x
        self.y = y
        self.image = image
        self.x1_rect = x1_rect
        self.x2_rect = x2_rect
        self.x_real_cm = x_real_cm
        self.y_real_cm = y_real_cm

    def the_same_laptop(self, x, y):
        """
        check if the at the new image we see a new laptop
        :param x: int
        :param y: int
        :return: bool
        """
        if x > self.x1_rect and x < self.x2_rect:
            return True
        else:
            return False

    def set_cordinates(self, x, y):
        self.x = x
        self.y = y

    def set_rect(self, x1_rect, x2_rect):
        self.x1_rect = x1_rect
        self.x2_rect = x2_rect

    def set_real_cordinates(self, x1_rect, r, theta):
        self.x_real_cm = r * math.cos(theta)
        self.y_real_cm = r * math.sin(theta)


def is_it_new_laptop(list_laptops, x, y, x1_rect, x2_rect):
    for laptop in list_laptops:
        if laptop.the_same_laptop(x, y):
            laptop.set_cordinates(x, y)
            laptop.set_rect(x1_rect, x2_rect)
            return False
    return True




def detect_laptops_and_their_angle():

    list_of_laptop = []
    list_of_last_recent_laptop = []
    new_list_laptop = []
    old_list_laptop = []
    changes = 0

    i = 0

    edge_x1 = 400
    edge_x2 = 0
    new_edge_x1 = [0, 0]
    new_edge_x2 = [0, 0]
    down_line = 180
    up_line = 20
    # start webcam
    cap = cv2.VideoCapture("200_cm_3_laptop.mp4")
    cap.set(3, 640)
    cap.set(4, 480)

    # model
    model = YOLO("yolo26n.pt")

    # object classes
    classNames = ["laptop"
                  ]


    while True:
        success, img = cap.read()
        results = model(img, stream=True)



        # coordinates
        for r in results:

            boxes = r.boxes

            for box in boxes:
                # bounding box
                cls = int(box.cls[0])
                if cls == 63 or cls == 72 or cls == 62:
                    x1, y1, x2, y2 = box.xyxy[0]
                    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)  # convert to int values


                    down_line = int(abs(0.2*(y1 - y2)))
                    if down_line < 15:
                        down_line = 15

                    # put box in cam
                    cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 255),1)  # you are the hashood

                    detect_angle1 = False
                    if detect_angle1:
                        try:
                            print(detect_front(img[(y1 - 5):(y1 + down_line), x1:x2]))
                            edge_x1, edge_x2 = image_draw_corner_of_computer(img[(y1 - 5):(y1 + down_line), x1:x2], edge_x1, edge_x2)
                            #check if it is only noice
                            if new_edge_x1[0] == edge_x1:
                                new_edge_x1[1] += 1
                                if new_edge_x1[1] >= 20:
                                    edge_x1=400
                                    new_edge_x1[1] = 0
                            else:
                                new_edge_x1[0] = edge_x1
                            if new_edge_x2[0] == edge_x2:
                                new_edge_x2[1] += 1
                                if new_edge_x2[1] >= 20:
                                    edge_x2= 0
                                    new_edge_x2[1] = 0
                            else:
                                new_edge_x2[0] = edge_x2

                        except:
                            print(detect_front(img[(y1):(y1 + down_line), x1:x2]))
                            edge_x1, edge_x2 = image_draw_corner_of_computer(img[(y1):(y1 + down_line), x1:x2], edge_x1, edge_x2)

                    center = (int((x1+x2)/2), int((y1+y2)/2))

                    #we add
                    if is_it_new_laptop(list_of_last_recent_laptop, center[0], center[1], x1,x2) and is_it_new_laptop(new_list_laptop, center[0], center[1], x1,x2):
                        new_list_laptop.append(Laptop(center[0], center[1], x1, x2, img))
                    else:
                        old_list_laptop.append(Laptop(center[0], center[1], x1, x2, img))





                    cv2.circle(img, center=(int((x1+x2)/2), int((y1+y2)/2)), radius=3, color=(0, 255, 0), thickness=4)



                    # confidence
                    confidence = math.ceil((box.conf[0] * 100)) / 100

                    print("Confidence --->", confidence)
                    # class name
                    # object details
                    org = [x1, y1]
                    font = cv2.FONT_HERSHEY_SIMPLEX
                    fontScale = 1
                    color = (255, 0, 0)
                    thickness = 2


        if len(list_of_last_recent_laptop) == 0:
            changes = 6

        if changes > 5:
            list_of_last_recent_laptop = new_list_laptop + old_list_laptop
            list_of_laptop += new_list_laptop
            new_list_laptop = []
            old_list_laptop = []
            changes = 0

        if len(new_list_laptop) >= 1:
            changes += 1
            new_list_laptop = []
            old_list_laptop = []




        print("number of laptops at room --->", len(list_of_last_recent_laptop))

        cv2.imshow('Webcam', img)
        if cv2.waitKey(1) == ord('q'):
            break


    cap.release()
    cv2.destroyAllWindows()


detect_laptops_and_their_angle()