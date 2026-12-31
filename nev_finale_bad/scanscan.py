from operator import truediv

import numpy as np

from ultralytics import YOLO
import time
import sys
import math
import cv2
import accurate_moving
import Laptop
import detect_angle
import move_matal
from nav_2_psuedo_code import rotate_car_large_angles, Circumvention
import radar_new as radar
#Change from here
from ultralytics import YOLO
import cv2
import math
import matplotlib.pyplot as plt
from detect_angle import *
import copy
from Laptop import *
from accurate_moving import *
from calibrate_usb import *
import square_detection
import radar_new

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


def initial_list_laptop(img, list_of_laptop, r=0, theta=0):
    global old_list_laptop, new_list_laptop, old_list_laptop, changes, list_of_last_recent_laptop
    global edge_x1, edge_x2, new_edge_x1, new_edge_x2, down_line, up_line
    # start webcam
    # cap = cv2.VideoCapture("240_cm_135.mp4")
    # cap.set(3, 640)
    # cap.set(4, 480)

    # model
    model = YOLO("yolo26n.pt")

    # object classes
    classNames = ["laptop"]
    # gfghfg

    if True:
        # success, img = cap.read()
        results = model(img, stream=True)
        # coordinates
        for re in results:

            boxes = re.boxes
            for box in boxes:
                # bounding box
                cls = int(box.cls[0])
                if cls == 63 or cls == 72 or cls == 62:
                    x1, y1, x2, y2 = box.xyxy[0]
                    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)  # convert to int values

                    down_line = int(abs(0.2 * (y1 - y2)))
                    if down_line < 15:
                        down_line = 15

                    # put box in cam
                    cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 255), 1)  # you are the hashood
                    detect_angle1 = True
                    if detect_angle1:
                        try:
                            edge_x1, edge_x2 = image_draw_corner_of_computer(img[(y1 - 5):(y1 + down_line), x1:x2],
                                                                             edge_x1, edge_x2)
                            # check if it is only noice
                            if new_edge_x1[0] == edge_x1:
                                new_edge_x1[1] += 1
                                if new_edge_x1[1] >= 20:
                                    edge_x1 = 400
                                    new_edge_x1[1] = 0
                            else:
                                new_edge_x1[0] = edge_x1
                            if new_edge_x2[0] == edge_x2:
                                new_edge_x2[1] += 1
                                if new_edge_x2[1] >= 20:
                                    edge_x2 = 0
                                    new_edge_x2[1] = 0
                            else:
                                new_edge_x2[0] = edge_x2
                        except:
                            edge_x1, edge_x2 = image_draw_corner_of_computer(img[(y1):(y1 + down_line), x1:x2], edge_x1,
                                                                             edge_x2)

                    center = (int((x1 + x2) / 2), int((y1 + y2) / 2))

                    # check if the center is the on computer
                    is_center_of_computer = False
                    if check_if_pixel_is_black(img[center[1] - 1][center[0] - 1]):
                        is_center_of_computer = True

                    # we add a new laptop
                    if is_it_new_laptop(img, list_of_laptop, center[0], center[1], x1, x2, r,
                                        theta) and is_it_new_laptop(img, list_of_last_recent_laptop, center[0],
                                                                    center[1], x1, x2, r, theta) and is_it_new_laptop(
                            img,
                            new_list_laptop, center[0], center[1], x1, x2, r, theta):
                        new_list_laptop.append(Laptop(center[0], center[1], x1, x2, img,
                                                      0, 0, detect_front(img[:, x1:x2])))




                    else:
                        print(6767676)
                        old_list_laptop.append(Laptop(center[0], center[1], x1, x2, img,
                                                      detect_front(img[:, x1:x2])))

                    cv2.circle(img, center=(int((x1 + x2) / 2), int((y1 + y2) / 2)), radius=3, color=(0, 255, 0),
                               thickness=4)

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

        if changes > -1:
            list_of_last_recent_laptop = new_list_laptop + old_list_laptop
            for l in new_list_laptop:
                list_of_laptop.append(l)
            new_list_laptop = []
            old_list_laptop = []
            changes = 0

        if len(new_list_laptop) >= 1:
            changes += 1
            new_list_laptop = []
            old_list_laptop = []

        print("number of laptops at room --->", len(list_of_laptop))

        # cv2.imshow('Webcam', img)
        # if cv2.waitKey(1) == ord('q'):
        #   break

    return list_of_laptop


def laptop_angles(img, list_of_laptop, r=0, theta=0):
    try:
        list_of_laptop = initial_list_laptop(img, list_of_laptop, r, theta)
    except:
        return list_of_laptop
    return list_of_laptop


def scan():
    # Ilayee addition
    matal_stepper = move_matal.MatalStepper()  # Matal class
    cv2.namedWindow("kk")

    # radar.measure_start(3)  # 0 = Unchanged
    # 1 = Short Range
    # 2 = Medium Range
    # 3 = Long Range
    radar.gamemode(0)  # Long range

    # step(float(sys.argv[1]))
    N = 120
    delta = 360 // N
    theta = list(range(0, N, delta))
    r = None
    theta = 0
    list_of_laptop = []
    cap = cv2.VideoCapture(2)
    time.sleep(1)
    cap.set(3, 1280)
    cap.set(4, 720)
    step_count = 0
    while True:

        # Ilayee
        time.sleep(1)
        r = radar.test_measure()
        if r == None:
            r = 0
        theta = matal_stepper.get_theta()  # Get current theta, initial was 0
        print(f'Dist: {r}, Theta: {theta}')

        success, img = cap.read()
        # time.sleep(0.1)
        # time.sleep(2)
        list_of_laptop = initial_list_laptop(img, list_of_laptop, r, theta)
        # cv2.imshow("kk", img)
        # time.sleep(3)
        # .destroyWindow("kk")

        print(f'num of leptops is: {len(list_of_laptop)}')
        cv2.imshow("kk", img)
        if cv2.waitKey(1) == ord('q'):
            print(list_of_laptop)
        try:
            for l in list_of_laptop:
                print("r=", l.r)
                print("theta=", l.theta)
        except:
            pass
        # Ilayeee
        # move the stepper and after it adapt the theta angle, 0.9 * 6 deg
        matal_stepper.step(4)  # Each step is 0.9 degree
        step_count += 1
        if theta > 40:
            break
    # Ilayee
    for i in range(step_count):
        matal_stepper.step(-4)
    # radar.measure_stop()
    filter_list_of_laptop = []
    for laptop in list_of_laptop:
        if laptop.r != 0:
            filter_list_of_laptop.append(laptop)
    return filter_list_of_laptop
