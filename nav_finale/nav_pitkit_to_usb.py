
from move_matal import MatalStepper
import time
import sys
import numpy as np
import math

import matplotlib.pyplot as plt

import functions_helper

import cv2
import driving
import accurate_moving
import math

car=driving.Vehicle()

BUFFER = 40
DIST_X = 40
DIST_Y = 4
COMP_LENGTH = 35


BETZALEL_DIST = 1.0


def mask_black(image):
    image1 = np.copy(image)
# Source - https://stackoverflow.com/a/75046306
# Posted by Mark Setchell
# Retrieved 2026-11-26, License - CC BY-SA 4.0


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
    image = image[100:500 ,: ]
    gradient_magnitude = mask_black(image)

    contours, _ = cv2.findContours(gradient_magnitude, cv2.RETR_TREE,
                                   cv2.CHAIN_APPROX_SIMPLE)
    x_min_y = 0
    y_min = 400
    x_max_y = 0
    y_max = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)
        valid = False
        

        # Shortlisting the regions based on there area.
        if area > 1000:
            approx = cv2.approxPolyDP(cnt,
                                      0.009 * cv2.arcLength(cnt, True), True)
            for point in approx:
                if point[0][1] < 250:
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
                   
            
            if (len(approx) >= 3) and (len(approx) <= 13) and valid:
                cv2.drawContours(image, [approx], 0, (0, 0, 255), 10)
                cv2.circle(image, (x_min_y, y_min), radius=3, color=(0, 255, 0), thickness=4)
                cv2.circle(image, (x_max_y, y_max), radius=3, color=(0, 255, 0), thickness=4)

    # Display result
    return y_max - y_min
   

SCAN_THETA = 130
COMP_LENGTH = 35

MATAL_BIAS = 3
EXTRA_MINIMUM_MATAL_BIAS = 3


def is_usb_c(img):
	dis = detect_high_of_type_c_entier(img)
	if dis > 100:
		return True
	else:
		return False

def go_to_insertion_side_from_back(x, y):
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


def brute_force_is_usb():
    CORRECTION_STEP_BACK= 5
    CORRECTION_ANGLE = 5
    CORRECTION_STEP_FORWARD = 30
    STEP_BACK_IMAGE = 1.2
    
    def take_step_back_and_image():
        # we assume we are exactly at the computer
        # so we take a correction step back for photo to get a nice photo
        # takes an image
        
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
        car.forward_distance(CORRECTION_STEP_FORWARD)
    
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
            return
        continue
    
    
    
def r_min_calibration():
    BACK_DISTANCE = 20
    L_WANTED = 10
    CONSTANT_BIAS_MATAL = 8
    BUFFER_GET_IN = 120
    SCAN_SPAN = 90
    #getting r_min
    
    r_min = functions_helper.find_r_min(SCAN_SPAN)
    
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
    #r_min = functions_helper.find_min_across_theta(180)
    #l = math.sqrt(r_min * r_min - D ^ 2)

        
def main():
    x,y = functions_helper.find_min_and_edges(SCAN_THETA)
    #print(f'coordiantes of comp ({x},{y})')
    go_to_insertion_side_from_back(x, y)
    
    r_min_calibration()
    # Brute force fixing position, is usb
    brute_force_is_usb()
    
    # We are supposed to be now very close to usb insertion spot

if __name__ == '__main__':
    main()


