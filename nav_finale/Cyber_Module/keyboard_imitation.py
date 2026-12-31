import time
import math

from hidpi import Keyboard, Mouse
from hidpi.keyboard_keys import *
from hidpi.mouse_buttons import *

def test_keyboard():
    print("Testing keyboard...")
    time.sleep(3)
    Keyboard.send_key(0, 0x28)
    time.sleep(1)
    Keyboard.send_text("behind blue eyes", delay=0.25)
    #time.sleep(1)
    Keyboard.send_key(0, 0x28)
    time.sleep(1)
    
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
    Keyboard.send_text("ilayee\\fuck", delay=0.25)
    Keyboard.send_key(KEY_LEFT_SHIFT, KEY_MINUS, hold=0.25) # underscore
    Keyboard.send_text("klein.txt D", delay=0.25)
    time.sleep(1)
    Keyboard.send_key(KEY_LEFT_SHIFT, 0x33, hold=0.25)
    time.sleep(1)
    Keyboard.send_key(0, 0x28, hold=0.25)
    time.sleep(1)
    Keyboard.release_keys()
    time.sleep(1)

def test_mouse():
    print("Testing mouse...")
    time.sleep(1)
    
    radius = 5
    
    for angle in range(0, 360, 1):
        x = int(radius * math.cos(math.radians(angle)))
        y = int(radius * math.sin(math.radians(angle)))
        Mouse.move(x, y)
        time.sleep(0.01)

if __name__ == "__main__":
    test_keyboard()
    print("Tested")

    
