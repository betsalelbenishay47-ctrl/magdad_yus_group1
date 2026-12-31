import time
import math

import sideways_new

from hidpi import Keyboard, Mouse
from hidpi.keyboard_keys import *
from hidpi.mouse_buttons import *

side_stepper = sideways_new.USBStepper_1()
insert_stepper = insert_usb_new.USBStepper()


# This whole method just writes the path into the PC
def test_keyboard():
    print("Testing keyboard...")
    time.sleep(3)
    Keyboard.send_key(0, 0x28)
    time.sleep(1)
    Keyboard.send_text("behind blue eyes", delay=0.25)
    #time.sleep(1)
    Keyboard.send_key(0, 0x28)
    time.sleep(1)
    
    # we want to replace with KEY_LEFTMETA
    Keyboard.send_key(KEY_LEFT_CTRL, 0x29)
    Keyboard.release_keys()
    time.sleep(1)
    Keyboard.send_text("cmd", delay=0.25)
    time.sleep(1)
    Keyboard.send_key(0, 0x28, hold=0.25)
    time.sleep(1)
    Keyboard.send_text("xcopy C", delay=0.25)
    time.sleep(1)
    Keyboard.send_key(KEY_LEFT_SHIFT, 0x33, hold=0.25)
    time.sleep(1)
    Keyboard.send_text("\\Users\\TLP\\Downloads\\test", delay=0.25)
    Keyboard.send_key(KEY_LEFT_SHIFT, KEY_MINUS, hold=0.25) # underscore
    Keyboard.send_text("ilayee\\klein", delay=0.25)
    Keyboard.send_key(KEY_LEFT_SHIFT, KEY_MINUS, hold=0.25) # underscore
    Keyboard.send_text("itai.txt D", delay=0.25)
    time.sleep(1)
    Keyboard.send_key(KEY_LEFT_SHIFT, 0x33, hold=0.25)
    time.sleep(1)
    Keyboard.send_key(0, 0x28, hold=0.25)
    time.sleep(1)
    Keyboard.release_keys()
    time.sleep(1)
    
    
    
STEPS_INSERT = 100
    
def insert():
    insert_stepper.step(STEPS_INSERT)

def remove():
    insert_stepper.step(-STEPS_INSERT)


if __name__ == "__main__":
	# everything here is not implemented
    ***
    # betalzel code with sideways
    insert()
    
    time.sleep(5)
    test_keyboard()
    
    remove()
    
    input("Notice the USB really disconnected")

    #ON SSH:
    #cd /
    #sudo mkdir media/DISK_<name>
    #sudo mount -o loop shared_storage.bin /media/DISK_<name>
    #NO SSH:
    #scp perry@172.20.10.6:/media/DISK_MEX/fuck_klein.txt /Users/ilayeesade/Documents/perry
