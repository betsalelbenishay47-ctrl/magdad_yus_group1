# this code is about getting the device from the keyboard-side of the laptop to the back-side.
#Initial condition: looking at the laptop, from the keyboard-side. with alpha above 10 degrees. distance of less than 30 cm

import math
import time

import accurate_moving
import radar_new as radar


THETA = 5
accumulated_angle = 0
LAPTOP_LENGTH = 36
LAPTOP_WIDTH = 25
LENGTITUDE_GAP = 10
RIGHT_ANGLE = 90

def rotate_matal(angle):
    print('rotating_matal' + str(angle) + 'degrees')

def rotate_car_large_angles(angle):
    print('rotate_car_large_angles' + str(angle) + 'degrees')

# returns distance in cm
def measure_distance():
    print('measure_distance')
    return 10

def distance_from_middle_screen():
    return 1

def is_matal_on_middle_screen():
    print('is_matal_on_screen')
    if distance_from_middle_screen() < 10:
        return True
    return False

def is_matal_on_screen():
    print('is_matal_on_screen')
    return True

def is_screen():
    print('is_screen')
    return True

def calculate_car_screen_angle(L1, L2, theta):
    global accumulated_angle
    accumulated_angle += theta
    print('calculate_car_screen_angle')
    L3 = math.sqrt(L1**2 + L2**2 - 2 * L1 * L2 * math.cos(theta))
    if L3 == 0:
        return 0
    alpha = math.asin(L2/L3 * math.sin(theta))
    return alpha

def move_car(distance):
    print('move_car' + str(distance) + 'cm')

def Circumvention():
    L1 = 0
    L2 = 0
    direction = -1
    change = 2*THETA
    car_screen_angle = 0
    while True:
        if is_matal_on_middle_screen()&(measure_distance()<=30):
            # measuring L1
            L1 = measure_distance() #change to average !!!!!!!!!!!###########!!!!!!!!!!!!
            # rotate angle THETA with the matal
            rotate_matal(THETA)
            while not is_matal_on_screen():
                rotate_matal(direction * change)
                direction = direction * -1
                change = change * 0.8
            # measuring L2
            L2 = measure_distance()
            car_screen_angle = calculate_car_screen_angle(L1, L2, accumulated_angle)

            pass # will this exit the main (!!!!!!!!###############!!!!!!!!!!!!)
        else:
            time.sleep(0.25)

    distance = L2
    direction = 1
    if (car_screen_angle>90):
        direction = -1
        rotate_car_large_angles(car_screen_angle - 180)
        move_car(LAPTOP_LENGTH / 2 - distance * math.sin(car_screen_angle) + LENGTITUDE_GAP)

    rotate_car_large_angles(car_screen_angle)
    move_car(LAPTOP_LENGTH / 2 - distance * math.cos(car_screen_angle) + LENGTITUDE_GAP)

    rotate_car_large_angles(distance * RIGHT_ANGLE)
    move_car(2*LAPTOP_WIDTH+LENGTITUDE_GAP)

    rotate_car_large_angles(distance * RIGHT_ANGLE)
    move_car(LAPTOP_LENGTH / 2 + LENGTITUDE_GAP)


if __name__ == '__main__':
    pass

import numpy as np

def distance_from_edges(r):
    N = len(r)
    gaurd_cells = 2
    data_cells = 2
    detect_factor = 2
    theta_zero = np.argmin(r)
    left_detection_index = 0
    right_detection_index = 0
    for i in range(theta_zero):
        if cfar(r, i, gaurd_cells, data_cells, theta_zero, detect_factor):
            left_detection_index = i
    for i in range(theta_zero, N-1, -1):
        if cfar(r, i, gaurd_cells, data_cells, theta_zero, detect_factor):
            right_detection_index_detection_index = i

def cfar(r, i, gaurd_cells, data_cells, theta_zero, detect_factor):
    sum = 0
    if i<theta_zero:
        for k in range(data_cells):
           sum += r[i+gaurd_cells+k]
        ref = sum/data_cells
        if r[i]>detect_factor*ref:
            return True
        else:
            return False
    if i>theta_zero:
        for k in range(data_cells):
           sum += r[i-gaurd_cells-k]
        ref = sum/data_cells
        if r[i]>detect_factor*ref:
            return True
        else:
            return False
    return False
