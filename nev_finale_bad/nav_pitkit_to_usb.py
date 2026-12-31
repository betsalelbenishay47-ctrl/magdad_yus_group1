from radar_new import *
from move_matal import MatalStepper
import time
import sys
import numpy as np
import math
import matplotlib.pyplot as plt

from calculate_new_axis import *
import functions_helper

BACK_DISTANCE = 20
L_WANTED = 10
D=12
BUFFER = 5

import accurate_moving

car=accurate_moving.Vehicle()

def turn_cw(theta):
	car.turn(2*theta)
	#car_angle += theta  strange behavior when uncommented
	return 0


DIST_X = 15
DIST_Y = 10
COMP_LENGTH = 35.5
ANTICLOCKWISE_RIGHT_ANGLE = -90

def go_to_insertion_side_from_back(x, y):
    car.forward_distance(COMP_LENGTH/2 - x + DIST_X)
    turn_cw(ANTICLOCKWISE_RIGHT_ANGLE)

    car.backward_distance(abs(y) + DIST_Y)
    turn_cw(ANTICLOCKWISE_RIGHT_ANGLE)

    car.backward_distance(BUFFER + DIST_X)

    print("going to insertion side - COMPLETE")

def main():
    x,y = get_x_y_perry()
    print(f'coordiantes of comp ({x},{y})')
    go_to_insertion_side_from_back(x, y)


    #getting r_min
    l=math.sqrt(r_min*r_min-D**2)

    # moving backwards
    car.backward_distance(BACK_DISTANCE)
    diff_l = l-L_WANTED

    # rotating theta degrees and moving back forward
    theta = math.degrees(math.atan2(diff_l, D))
    car.turn_cw(theta)
    s = math.sqrt(BACK_DISTANCE*BACK_DISTANCE+diff_l*diff_l) + BUFFER
    car.forward_distance(s)

    #Checking that we are in teh inserting zone:
    r_min = functions_helper.find_min_across_theta(180)
    l = math.sqrt(r_min * r_min - D**2)
    if (l-L_WANTED) <= 1:
        #insert USB
        print("insert USB process")

if __name__ == '__main__':
    main()
