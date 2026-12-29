import numpy as np
from detect_angle import *

def check_if_pixel_is_black(pixel):
    if pixel[0] < 50 and pixel[1] < 50 and pixel[2] < 50:
        return True
    else:
        return False


def pass_only_black_color(img):
    image = np.copy(img)

    # Convert Image to Image HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Defining lower and upper bound HSV values
    lower = np.array([0, 0, 0])
    upper = np.array([360,255,80])
    # Get green color
    green = np.uint8([[[255, 0, 0]]])


    # Defining mask for detecting color
    mask = cv2.inRange(hsv, lower, upper)
    #cv2.imshow("mask", mask)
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
    def __init__(self,x, y, x1_rect, x2_rect ,image = [], r=0, theta=0, is_front=True):
        self.x = x
        self.y = y
        self.image = image
        self.x1_rect = x1_rect
        self.x2_rect = x2_rect
        self.x_real_cm = r * np.cos(theta)
        self.y_real_cm = r * np.cos(theta)
        self.is_front = is_front
        self.r = r
        self.theta = theta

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

    def set_coordinate_by_image(self, x, y):
        self.x = x
        self.y = y

    def set_rect(self, x1_rect, x2_rect):
        self.x1_rect = x1_rect
        self.x2_rect = x2_rect

    def set_real_cordinates(self, r, theta):
        self.x_real_cm = r * math.cos(theta)
        self.y_real_cm = r * math.sin(theta)
        self.r = r
        self.theta = theta

    def set_is_front(self, is_front):
        self.is_front = is_front

    def how_much_angle_move(self):
        theta_for_pixel = 1
        return theta_for_pixel * (self.x - len(self.image[0]))

    def set_image(self, image):
        self.image = image


def is_it_new_laptop(img, list_laptops, x, y, x1_rect, x2_rect, r, theta):
    for laptop in list_laptops:
        if laptop.the_same_laptop(x, y):
            laptop.set_cordinates(x, y)

            # check if the center is in center of picture
            error = 50
            if x < len(img[0]) / 2 + error and x > len(img[0]) / 2 - error:
                print(f'the x value of the computer is {x} and the size is {len(img[0])/2}, the r value is {r} and the theta value is {theta}')

                laptop.set_real_cordinates(r, theta)
                print(f'the leptop r is {laptop.r} and the angle is {laptop.theta}')
                #check if we are at front
                laptop.set_is_front(detect_front(img[:, x1_rect:x2_rect]))

            laptop.set_rect(x1_rect, x2_rect)
            return False
    return True

