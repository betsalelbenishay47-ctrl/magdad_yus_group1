import cv2
import math

import copy
import numpy as np

def mask_black(image):
    image1 = np.copy(image)

    # Convert Image to Image HSV
    hsv = cv2.cvtColor(image1, cv2.COLOR_BGR2HSV)

    # Defining lower and upper bound HSV values
    lower = np.array([0, 0, 0])
    upper = np.array([360,255,90])



    # Defining mask for detecting color
    mask = cv2.inRange(hsv, lower, upper)
    # Display Image and Mask


    return mask
def detect_high_of_type_c_entier(image):
    gradient_magnitude = mask_black(image)

    contours, _ = cv2.findContours(gradient_magnitude, cv2.RETR_TREE,
                                   cv2.CHAIN_APPROX_SIMPLE)

    y_min = 400
    x_min_y = 0
    y_max = 0
    x_max_y = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)

        # Shortlisting the regions based on there area.
        if area > 10000:
            approx = cv2.approxPolyDP(cnt,
                                      0.009 * cv2.arcLength(cnt, True), True)
            for point in approx:
                if point[0][1] <= y_min:
                    x_min_y = point[0][0]
                    y_min = point[0][1]
                if point[0][1] > y_max:
                    y_max = point[0][1]
                    x_max_y = point[0][0]

            # Checking if the no. of sides of the selected region is 7.
            if (len(approx) >= 3) and (len(approx) <= 13):
                cv2.drawContours(image, [approx], 0, (0, 0, 255), 10)

    cv2.circle(image, (x_max_y, y_max), radius=3, color=(0, 255, 255), thickness=4)
    cv2.circle(image, (x_min_y, y_min), radius=3, color=(0, 255, 255), thickness=4)

    # Display result
    cv2.imshow("max and min high", image)
    cv2.waitKey(0)
    return y_max - y_min

def detect_usb_entier(image):
    gradient_magnitude = mask_black(image)

    contours, _ = cv2.findContours(gradient_magnitude, cv2.RETR_TREE,
                                   cv2.CHAIN_APPROX_SIMPLE)
    x_min = 0
    y_min = 500

    for cnt in contours:
        area = cv2.contourArea(cnt)

        # Shortlisting the regions based on there area.
        if area > 10000:
            approx = cv2.approxPolyDP(cnt,
                                      0.009 * cv2.arcLength(cnt, True), True)
            for point in approx:
                if point[0][0] > x_min:
                    x_min = point[0][0]
                    y_min = point[0][1]


            # Checking if the no. of sides of the selected region is 7.
            if (len(approx) >= 3) and (len(approx) <= 13):
                cv2.drawContours(image, [approx], 0, (0, 0, 255), 10)



                cv2.circle(image, (x_min, y_min), radius=3, color=(0, 255, 0), thickness=4)

    # Display result
    cv2.circle(image1, (x_min, y_min), radius=1, color=(0, 255, 0), thickness=3)
    cv2.imshow("Sobel Edge Detection", image)
    cv2.waitKey(0)
    return x_min, y_min


def distance_between_points_x(point1, point2):
    return point1[0] - point2[0]


def distance_between_image(image1, image2):
    point1 = detect_usb_entier(image1)
    point2 = detect_usb_entier(image2)
    return distance_between_points_x(point1, point2)



image1 = cv2.imread("T_C_25.png")
image2 = cv2.imread("T_C_25.png")
cv2.imshow("Sobel Edge Detection", image1)
cv2.waitKey(0)

pixel = 410
mm = 65
change_rate = 6.5/ 410

def distance_to_move_mm(image1, image2):
    if detect_usb_entier(image2)[0] > 630:
        return 20
    return - change_rate * distance_between_image(image1, image2)


def virtual_machine():
    x = distance_to_move_mm(image1, image2[:,100:500])
    cv2.imshow("Virtual Machine", image2[:,int(100 + 0.1 * x/ change_rate) :int(500 +0.1* x/ change_rate)])
    cv2.waitKey(0)

x = detect_usb_entier(image1[0:300,:])
print(x[0],x[1])
print(detect_high_of_type_c_entier(image2[0:300,:]))

"""
סדר הפעולות להתחלת ניסויים: 
1. לחבר את עצמנו לרסברי ולפתוח עמוד חדש עם הקוד שנועד למצוא את הנקודות.
2. לכייל את הקוד במידת הצורך. 
3. ליצור טבלה מסודרת של מרחק הגבוה והנקודה בה נמצאת הimage 0. 
4. לנסות לראות האם זה משהו שאפשר לכייל אנליטית ולא רק ע"י ניסוי וטעייה.
5. להטמיע בתוך הקוד הכללי.
6. לערוך בדיקות.

"""