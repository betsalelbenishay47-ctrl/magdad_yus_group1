from stepper_call import *
import math

def back_to_the_start():
    car.move_forward(70)
    angle = -1 * _find_angle()
    car.turn(angle)
    car.move_forward(car.R)

def _find_angle():
    return = math.degrees(math.arctan(car.y / car.x))
    

def reset_coords():
    info_tuple = (car.x, car.y, car.R, car.theta)

    car.x = 0
    car.y = 0
    car.theta = 0
    car.R = 0

    return info_tuple

    
    