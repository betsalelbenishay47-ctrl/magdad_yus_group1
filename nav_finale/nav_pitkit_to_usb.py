
from move_matal import MatalStepper
import time
import sys
import numpy as np
import math

import matplotlib.pyplot as plt

from functions_helper import *

import cv2
import driving
import math


BUFFER = 40
DIST_X = 40
DIST_Y = 4
COMP_LENGTH = 35


BETZALEL_DIST = 1.0

from calibrate_usb import mask_black, detect_high_of_type_c_entier, is_usb_c
   

SCAN_THETA = 130
COMP_LENGTH = 35

MATAL_BIAS = 3
EXTRA_MINIMUM_MATAL_BIAS = 3

def go_to_insertion_side_from_back(x, y):
	#print("CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC", x,y)
    car.forward_distance(COMP_LENGTH/2 - x + DIST_X)
    time.sleep(0.5)
    car.turn_left_angle(100) # just turn left 90 angle
    time.sleep(0.5)

    # we need to calibrate dist_y accordingly
    car.forward_distance(abs(y) + DIST_Y)
    time.sleep(0.5)
    car.turn_left_angle(100) # just turn left 90 angle
    time.sleep(0.5)
    time.sleep(2)
	
    try: 
        car.forward_distance(BUFFER + DIST_X)
    except:
         print("going to insertion side - COMPLETE")	
    print("going to insertion side - COMPLETE")


GAP_X = 20
GAP_Y = 15

def go_to_back_from_front(x, y):
    print("CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC", x,y)
    car.forward_distance(COMP_LENGTH/2 - x + GAP_X)
    time.sleep(0.5)
    car.turn_left_angle(100) # just turn left 90 angle
    time.sleep(0.5)

    # we need to calibrate dist_y accordingly
    car.forward_distance(abs(y) + GAP_Y)
    time.sleep(0.5)
    car.turn_left_angle(100) # just turn left 90 angle
    time.sleep(0.5)
    time.sleep(2)

    car.forward_distance(COMP_LENGTH/2 + GAP_X)
    print("going to back side - COMPLETE")


def brute_force_is_usb():
    CORRECTION_STEP_BACK= 5
    CORRECTION_ANGLE = 5
    CORRECTION_STEP_FORWARD = 30
    STEP_BACK_IMAGE = 1.7
    
    def take_step_back_and_image():
        # we assume we are exactly at the computer
        # so we take a correction step back for photo to get a nice photo
        # takes an image
        
        # do not take a step back for now
        time.sleep(1)
        car.backward_distance(STEP_BACK_IMAGE)
        cap = cv2.VideoCapture(0)
        time.sleep(1)
        ret, frame = cap.read()
        ret, frame = cap.read()
        ret, frame = cap.read()
        ret, frame = cap.read()
        ret, frame = cap.read()
        ret, frame = cap.read()
        if ret:
            cv2.imwrite("snapshot_stepback.png", frame)
        cap.release()
        
        return frame
    
    def usual_manuver():
        car.backward_distance(CORRECTION_STEP_BACK)
        car.turn_left_angle(CORRECTION_ANGLE)
        car.slow_forward_distance(CORRECTION_STEP_FORWARD)
    
    is_usb = False
    while True:
        image = take_step_back_and_image()
        print('step_back_image')
        is_usb = is_usb_c(image)
        if is_usb==False:
            try:
                print('usb not found')
                usual_manuver()
            except:
                print('stuck encoder')
            print('finished manuever')
        if is_usb==True:
            print('found USB!')
            try:
                car.backward_distance(CORRECTION_STEP_BACK)
                car.turn_left_angle(2)
                car.slow_forward_distance(CORRECTION_STEP_FORWARD)
            except:
                print('finished manuver')
            car.backward_distance(STEP_BACK_IMAGE)
            # try:
            #     time.sleep(5)
            #     print('backward')
            #     car.backward_distance(2)
            #     time.sleep(1)
            # except:
            #     time.sleep(1)
            #     print('backward')
            #     car.backward_distance(2)
            return
        continue
    
    
    
def r_min_calibration():
    BACK_DISTANCE = 20
    L_WANTED = 10
    CONSTANT_BIAS_MATAL = 8
    BUFFER_GET_IN = 120
    SCAN_SPAN = 90
    #getting r_min
    
    r_min = find_r_min(SCAN_SPAN)
    
    # Ilayee needs to give a function to r_min
    l=math.sqrt(r_min*r_min-CONSTANT_BIAS_MATAL**2)
    
    diff_l = l-L_WANTED
    print(f'measure l (r_min): {l}, diff_l:{diff_l}')
    
    #moving backwards
    car.backward_distance(BACK_DISTANCE)

    #rotating theta degrees and moving back forward
    theta = math.atan2(diff_l, CONSTANT_BIAS_MATAL + BACK_DISTANCE) * 180 / math.pi
    
    print(f'measure theta (r_min): {theta}')
    car.turn_angle(-theta)
    s = math.sqrt(BACK_DISTANCE*BACK_DISTANCE+diff_l*diff_l) + BUFFER_GET_IN
    print(f'measure s (r_min): {s}')
    try:
        car.forward_distance(s)
    except:
        print('finished motion forward')

    #Checking that we are in teh inserting zone:
    #r_min = find_min_across_theta(180)
    #l = math.sqrt(r_min * r_min - D ^ 2)


def nav_front_to_back():
    x,y,delta_theta = go_around(SCAN_THETA)
    car.turn_angle(delta_theta + 90)
    go_to_back_from_front(x, y)
        
def main():
    #x,y,delta_theta = go_around(SCAN_THETA)
    #car.turn_angle(delta_theta + 90)
    #go_to_back_from_front(x, y)
    nav_front_to_back()

    x,y = find_min_and_edges(SCAN_THETA)
    #print(f'coordiantes of comp ({x},{y})')
    go_to_insertion_side_from_back(x, y)
    
    #r_min_calibration()
    # Brute force fixing position, is usb
    brute_force_is_usb()
    
    # We are supposed to be now very close to usb insertion spot

if __name__ == '__main__':
    main()


