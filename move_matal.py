import time
import sys
import math

from hidpi import Keyboard, Mouse
from hidpi.keyboard_keys import *
from hidpi.mouse_buttons import *
from stepper import Stepper


SPEED = 2

def move_angle(angle):
    motorL = Stepper(2048, 26, 16, 20, 21)
    motorL.set_speed(SPEED)
    #await motorL.s
    motorL.step(int(angle / 1.8)*1.02)
    motorL.stop()


def step(steps):
    motorL = Stepper(2048, 26, 16, 20, 21)
    motorL.set_speed(SPEED)
    #await motorL.s
    motorL.step(steps)
    motorL.stop()

if __name__ == '__main__':
    step(float(sys.argv[1]))
