import cv2
import math
import copy
import numpy as np
# import pipeline
from insert_usb_new import *
import time
from sideways_new import *

injector = USBStepper()


def mask_black(image):
    image1 = np.copy(image)
    # Source - https://stackoverflow.com/a/75046306
    # Posted by Mark Setchell
    # Retrieved 2026-11-26, License - CC BY-SA 4.0

    # Convert Image to Image HSV
    hsv = cv2.cvtColor(image1, cv2.COLOR_BGR2HSV)

    # Defining lower and upper bound HSV values
    lower = np.array([0, 0, 0])
    upper = np.array([360, 255, 90])

    # Defining mask for detecting color
    mask = cv2.inRange(hsv, lower, upper)
    # Display Image and Mask

    return mask


def detect_usb_entier(image):
    image = image[0:400, :]
    gradient_magnitude = mask_black(image)

    contours, _ = cv2.findContours(gradient_magnitude, cv2.RETR_TREE,
                                   cv2.CHAIN_APPROX_SIMPLE)
    x_min = 0
    y_min = 500

    for cnt in contours:
        area = cv2.contourArea(cnt)
        valid = False

        # Shortlisting the regions based on there area.
        if area > 1000:
            approx = cv2.approxPolyDP(cnt,
                                      0.009 * cv2.arcLength(cnt, True), True)
            for point in approx:
                if point[0][1] < 150:
                    valid = True
            for point in approx:
                if point[0][0] > x_min and valid:
                    x_min = point[0][0]
                    y_min = point[0][1]

            # Checking if the no. of sides of the selected region is 7.

            if (len(approx) >= 3) and (len(approx) <= 13) and valid:
                cv2.drawContours(image, [approx], 0, (0, 0, 255), 10)
                cv2.circle(image, (x_min, y_min), radius=3, color=(0, 255, 0), thickness=4)

    # Display result
    return x_min, y_min


def detect_high_of_type_c_entier(image):
    image = image[0:400, :]
    gradient_magnitude = mask_black(image)

    contours, _ = cv2.findContours(gradient_magnitude, cv2.RETR_TREE,
                                   cv2.CHAIN_APPROX_SIMPLE)
    x_min_y = 0
    y_min = 400
    x_max_y = 0
    y_max = 0
    there_is_countour = False

    for cnt in contours:
        area = cv2.contourArea(cnt)
        valid = False

        # Shortlisting the regions based on there area.
        if area > 1000:
            approx = cv2.approxPolyDP(cnt,
                                      0.009 * cv2.arcLength(cnt, True), True)
            for point in approx:
                if point[0][1] < 150:
                    valid = True
                    
            for point in approx:

                if point[0][1] <= y_min and valid:
                    x_min_y = point[0][0]
                    y_min = point[0][1]

            # Checking if the no. of sides of the selected region is 7.
            for point in approx:

                if point[0][1] >= y_max and valid:
                    x_max_y = point[0][0]
                    y_max = point[0][1]
                    print(y_max)

            if (len(approx) >= 3) and (len(approx) <= 13) and valid:
                cv2.drawContours(image, [approx], 0, (0, 0, 255), 10)
                cv2.circle(image, (x_min_y, y_min), radius=3, color=(0, 255, 0), thickness=4)
                cv2.circle(image, (x_max_y, y_max), radius=3, color=(0, 255, 0), thickness=4)
                there_is_countour = True

    # Display result
    cv2.imwrite("8888.png", image)
    print("dis:", y_max - y_min)
    if not there_is_countour:
        return 0
    return y_max - y_min


def distance_between_points_x(point1, point2):
    return point1[0] - point2[0]


def distance_between_image(image1, image2):
    point1 = detect_usb_entier(image1)
    a = 1.0242
    b = 345.23
    point2_x = a * detect_high_of_type_c_entier(image1) + b
    return point1[0] - point2_x


# Acynchronous mode example
import asyncio
import sys


# from async_stepper import AsyncStepper

# Motor side:
# - Positive - we distance the module and the engine
# - Negative - we get closer

# Motor Right (Looking at the direction of the usb):
# - Positive - CCW
# - Negative - CC

# Motor Left (Looking at the direction of the usb):
# - Positive - CC
# - Negative - CCW

async def main_new(a):
    motorS = AsyncStepper(2048, 21, 26, 16, 20)
    motorS.set_speed(30)
    b = int(a * 67.114)
    await motorS.step(b)

    motorS.stop()
    await asyncio.sleep(0.5)


def sideways(a):
    asyncio.run(main_new(a))


pixel = 616 - 157
mm = 6.5
change_rate = mm / pixel


def distance_to_move_mm(image1, image2):
    global change_rate
    if detect_usb_entier(image1)[0] > 630:
        return - 4

    var = distance_between_image(image1, image2)
    print(f'Distance at pixel: {var}')
    return - change_rate * var


def check():
    cap = cv2.VideoCapture(0)
    time.sleep(1)
    ret, frame = cap.read()
    position_x = 0
    mover = USBStepper_1()
    var_for_mm = 50
    print("is", is_usb_c(frame))
    print("x:", detect_usb_entier(frame))
    cap.release()
    return True


def calibrate_usb():
    cap = cv2.VideoCapture(0)
    time.sleep(1)
    ret, frame = cap.read()
    position_x = 0
    mover = USBStepper_1()
    var_for_mm = 50

    var = distance_to_move_mm(frame, frame)
    print(var)
    while (abs(var) >= 1):
        ret, frame = cap.read() 
        time.sleep(1)
        var = distance_to_move_mm(frame, frame)
        mover.step(var * var_for_mm)
        print(f'Distance mm: {var}')
        position_x += var
        if abs(position_x) > 12:
            print("error out of the range!!!")
            mover.step(-position_x)
            return False
    cap.release()
    injector.insert()
    return True


def is_usb_c(img):
    dis = detect_high_of_type_c_entier(img)
    if dis > 73 and dis < 300:
        return True
    else:
        return False

check()
