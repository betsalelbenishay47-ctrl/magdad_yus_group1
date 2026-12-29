import numpy as np

from finding_min_dist import *

DEI = 23 #distance from computer of eraser 23.5 L1
DET = 25 #distance from computer of eraser 26   L2
DEY = -22 #distance from computer of eraser 21   y 
DEX = -8 #distance from computer of eraser 10   x 
DEL = 25 #distance from computer of eraser 21   l1
DER = 34 #distance from computer of eraser 36   l1
#initial is (-8, -22)
#end we hope is  is (0, 20)


class Car:
    angle = 0
    x = 0
    y = 0

def turn_car(car, angle):
    #turns the car by angle degrees
    #need to make sure that turning the car wont change the distance that much, mainly by putting the camera in the stationary point
    car.angle+=angle
    return 0

def move(car, x):
    #drives x cm forward
    car.x+=x*np.cos(car.angle)
    car.y+=x*np.sin(car.angle)

    return 0

def get_cur_pos_for_computer_x(computer_length):
    l1, l2 = get_edges_distances()
    #x = (computer_length ** 2 + l1 ** 2 - l2 ** 2 ) / 2 / computer_length
    # y = -np.sqrt(l1 ** 2 - x ** 2)
    y = DEY
    x = -np.sqrt(DEI ** 2 - y ** 2)
    return x, y

def get_adjust_alpha(theta):
    distance_L, distance_R = find_first_and_last_theta(theta) 
    x = np.sqrt(distance_L ** 2 + distance_R ** 2 - 2 * distance_L * distance_R * np.cos(theta))
    alpha = np.arcsin(distance_R * np.sin(theta) / x)
    return alpha

def get_edges_distances():
    distance_edgeL = DEL
    distance_edgeR = DER
    return distance_edgeL, distance_edgeR

def go_perp_to_computer(car, theta):
    turn_car(car, np.pi / 2 - get_adjust_alpha(theta))

def go_to_dest(car, initial_pos, final_pos):
    # We assume we start at 90 percent direction  
    # which means car.angle = 0
    xi, yi = initial_pos
    xe, ye = final_pos
    move(car, (xe - xi))
    turn_car(car, np.pi / 2) # we move a 90 angle
    move(car, (ye - yi))

def from_start_to_finish(car, computer_length, theta, end_distance):
    print(f'Begin: {(car.x, car.y)}')

    initial_position = get_cur_pos_for_computer_x(computer_length)

    go_perp_to_computer(car, np.pi / 2 - get_adjust_alpha(theta))

    go_to_dest(car, initial_position, (0, -end_distance))

    print(f'End: {(car.x, car.y)}')


car = Car()
from_start_to_finish(car, 35, np.radians(30), 20)
