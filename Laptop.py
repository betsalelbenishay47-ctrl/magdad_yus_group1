import numpy as np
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


def is_it_new_laptop(img, list_laptops, x, y, x1_rect, x2_rect, r, theta):
    for laptop in list_laptops:
        if laptop.the_same_laptop(x, y):
            laptop.set_cordinates(x, y)

            # check if the center is in center of picture
            error = 20
            if x < len(img) / 2 + error and x > len(img) / 2 - error:
                laptop.set_real_cordinates(r, theta)
                #check if we are at front
                laptop.set_is_front(detect_front(img[:, x1_rect:x2_rect]))

            laptop.set_rect(x1_rect, x2_rect)
            return False
    return True

