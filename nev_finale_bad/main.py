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
#import laptop_angles
#from sagi import square_detection
import move_matal
from nav_2_psuedo_code import rotate_car_large_angles, Circumvention
import radar_new as radar
from scanscan import *
from navigatenavigate import *
#from radar_new import measure, measure_start, measure_stop
frame_x_size = 1280  # in pixals
frame_y_size = 720  # not the true numbers
safty_range_for_pixals = 20
dis_angle_vec = []
safty_distance = 20  # in cm
camera_angle = 0  # the angle of the camera relative to the car moving direction
dis_max_error = 2
angle_per_pixal = 0.1  # needs to be calculated might not be linear
car_x_val = 0
car_y_val = 0
car_angle = 0
total_num_of_computers = 0  # needs to add this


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

car=accurate_moving.Vehicle()



def take_distance_messurment():
    # take a messurment of the distance using the laser rangefinder
    dis = radar.measure_adaptive()
    if dis == None:
        dis = 0
    return dis




############## Nav psudo code 2 - START #####################################


NUM_OF_STEPS = 8
accumulated_angle = 0
LAPTOP_LENGTH = 36
LAPTOP_WIDTH = 25
LENGTITUDE_GAP = 10
RIGHT_ANGLE = 90

def calculate_car_screen_angle(L1, L2, theta):
    global accumulated_angle
    accumulated_angle += theta
    print('calculate_car_screen_angle')
    L3 = math.sqrt(L1**2 + L2**2 - 2 * L1 * L2 * math.cos(theta))
    if L3 == 0:
        return 0
    alpha = math.asin(L2/L3 * math.sin(theta))
    return alpha

def Circumvention():
    # measuring L1
    matal_stepper = move_matal.MatalStepper()  # Matal class
    L1 = take_distance_messurment()
    # rotate angle THETA with the matal
    matal_stepper.step(NUM_OF_STEPS) #each step is 0.8 -> 7.2 degrees
    # measuring L2
    L2 = take_distance_messurment()
    car_screen_angle = calculate_car_screen_angle(L1, L2, accumulated_angle)

    turn_cw(RIGHT_ANGLE)
    distance = L1

    #turn_cw(car_screen_angle)
    move_front(LAPTOP_LENGTH / 2 + 2*LENGTITUDE_GAP)

    turn_cw(-RIGHT_ANGLE)
    move_front(2*LAPTOP_WIDTH+LENGTITUDE_GAP)

    turn_cw( -RIGHT_ANGLE)
    move_front(LAPTOP_LENGTH / 2 + LENGTITUDE_GAP)



############## Nav psudo code 2 - END #####################################





def the_function_that_we_dont_need():
    print("we are loser but not like tsevet phink")
    print("everybody hate tsevet phink")
    print("despite this fact, it's our responsability")






if __name__ == '__main__':

    ####################first section - scan ##########################

    list_of_laptop_real = scan()
    print("num of laptops are:", len(list_of_laptop_real))

    ####################navigate to each laptop######################
    for laptop in list_of_laptop_real:
        password = navigate(laptop, list_of_laptop_real) 
        if password != 0:
            break

    #################### move near to computer########################



    #################### enter the USB to laptop #####################

    usb_in = calibrate_usb()
    i = 0
    while not usb_in:
        i += 1
        move_front(-2)
        # call to function that Itai did. to precise the position
        usb_in = calibrate_usb()
        if i > 10:
            the_function_that_we_dont_need()
            break

    ###### now cyber (cyber) for the laptop and sending th file ########
























#To here




################# garbage ################################
"""



def get_computers_mapping():
    num_of_computers = get_num_of_computers()
    photo = get_photo()
    loc = get_comp(photo)
    for i in range(num_of_computers):
        while (abs(loc[i] - frame_x_size / 2) > safty_range_for_pixals):
            turn_camera((loc[i] - frame_x_size / 2) * angle_per_pixal)  # might be minus that
            photo = get_photo()
            loc = get_comp(photo)
            dis = take_distance_messurment()
            dis_angle_vec.append((dis, camera_angle))

    return dis_angle_vec


# dis_angle_vector=get_num_of_computers()

def move_to_first_computer(vec):
    turn_car(vec[0][1])  # the second entry (angle) of the first computer
    move(vec[0][0] - safty_distance)
    vec = get_comp()
    while abs(vec[0][0] - frame_x_size / 2) > safty_range_for_pixals:
        turn_camera((vec[0][0] - frame_x_size / 2) * angle_per_pixal)  # might be minus that
    if abs(take_distance_messurment() - safty_distance) < dis_max_error:
        return True

    return False


def go_to_loc(x, y, safe_dis):
    safty = 0
    if safe_dis:
        safty = safty_distance

    m = (y - car_y_val) / (x - car_x_val)
    theta = np.atan(m) * 180 / np.pi  # might need to use the atan better because
    dis = np.sqrt((x - car_x_val) ** 2 + (y - car_y_val) ** 2)
    turn_cw(theta)
    move(dis - safty)
    return 0


def see_if_there_is_a_computer_there(x, y):
    m = (y - car_y_val) / (x - car_x_val)
    theta = np.atan(m) * 180 / np.pi  # might need to use the atan better because
    turn_camera(
        theta - car_angle - camera_angle)  # needed to get the relative angle out of the absolute angle, might be a minus sign there
    vec = get_comp()
    a = 0
    for i in vec:
        if abs(i[0] - frame_x_size / 2) < safty_range_for_pixals:
            a = 1
    if a == 1:
        return True
    else:
        return False


def move_car_to_comper(n, dis_angle_comp_vector):
    target_comp_dis, target_comp_angle = dis_angle_comp_vector[n]
    target_comp_x = target_comp_dis * np.cos(target_comp_angle * np.pi / 180)
    target_comp_y = target_comp_dis * np.sin(target_comp_angle * np.pi / 180)
    m = (target_comp_y - car_y_val) / (target_comp_x - car_x_val)
    # relative_angle=np.atan(m)*180/np.pi  #might need a better atan
    # turn_camera((relative_angle-camera_angle-car_angle)*np.pi/180)
    b = car_y_val - m * car_x_val
    a = 0
    sgn_x = np.sign(target_comp_x - car_x_val)
    sgn_y = np.sign(target_comp_y - car_y_val)
    x = 0
    y = 0
    for i in range(total_num_of_computers):
        if i != n:
            dis = dis_angle_comp_vector[i][0]
            angle = dis_angle_comp_vector[i][1]
            x = dis * np.cos(angle * np.pi / 180)
            y = dis * np.sin(angle * np.pi / 180)
            d = abs(m * x - y + b) / np.sqrt(m ** 2 + 1)

            if (((sgn_x == 1) and (x > car_x_val)) or ((sgn_x == -1) and (x < car_x_val))) and (
                    ((sgn_y == 1) and (y > car_y_val)) or ((sgn_y == -1) and (
                    y < car_y_val))):  # this checks if the abstracting object is in the right range (might be important for objects that are not in the range as a whole but a part of them is
                if d < safty_distance:
                    a = 1
                    break
    if a == 0:
        turn_cw(target_comp_angle - car_angle)  # might be minus that
        turn_camera(-camera_angle)
        how_much_to_drive = take_distance_messurment()
        move(how_much_to_drive - safty_distance)
        return 0
    if a == 1:
        turn_cw(target_comp_angle - car_angle)  # might be minus that
        x_safty = (y + x / m - b) / (m + 1 / m)
        y_safty = x_safty * m + b
        dis_untill_not_safe = np.sqrt((car_x_val - x_safty) ** 2 + (car_y_val - y_safty) ** 2)
        move(
            dis_untill_not_safe - safty_distance)  # might need to be not safe dis i dont know the x and y are the courdinates of the point when the hight meets the line
        turn_cw(90 * np.sign(m * x - y + b))  # might be minus that
        move(safty_distance)
        turn_cw(-90 * np.sign(m * x - y + b))  # might be minus that
        move(2 * safty_distance)
        turn_cw(-90 * np.sign(m * x - y + b))  # might be minus that
        move(safty_distance)
        turn_cw(90 * np.sign(m * x - y + b))  # might be minus that

        move_car_to_comper(n, dis_angle_comp_vector)  # in recursion so that if i see more computers
        return 0

"""