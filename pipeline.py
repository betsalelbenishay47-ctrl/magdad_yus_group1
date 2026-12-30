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

# Acynchronous mode example
import asyncio
from async_stepper import AsyncStepper

# Motor side: 
# - Positive - we distance the module and the engine
# - Negative - we get closer

# Motor Right (Looking at the direction of the usb): 
# - Positive - CCW
# - Negative - CC

# Motor Left (Looking at the direction of the usb): 
# - Positive - CC
# - Negative - CCW

NUM_STEPS = -75
SPEED = 2

async def remove_run():
    motorR = AsyncStepper(2048, 5, 6, 13, 19)
    motorL = AsyncStepper(2048, 27, 22, 23, 24)
    motorR.set_speed(SPEED)
    motorL.set_speed(SPEED)
    #await asyncio.gather(motor1.step(4096), motor2.step(4096))
    await asyncio.gather(motorL.step(-NUM_STEPS),motorR.step(-NUM_STEPS))
    motorR.stop()
    motorL.stop()

def remove():
    asyncio.run(remove_run())

# Acynchronous mode example
import asyncio
from async_stepper import AsyncStepper

# Motor side: 
# - Positive - we distance the module and the engine
# - Negative - we get closer

# Motor Right (Looking at the direction of the usb): 
# - Positive - CCW
# - Negative - CC

# Motor Left (Looking at the direction of the usb): 
# - Positive - CC
# - Negative - CCW

SPEED = 2

async def insert_run():
    motorR = AsyncStepper(2048, 5, 6, 13, 19)
    motorL = AsyncStepper(2048, 27, 22, 23, 24)
    motorR.set_speed(SPEED)
    motorL.set_speed(SPEED)
    #await asyncio.gather(motor1.step(4096), motor2.step(4096))
    await asyncio.gather(motorL.step(NUM_STEPS),motorR.step(NUM_STEPS))
    motorR.stop()
    motorL.stop()

def insert():
    asyncio.run(insert_run())


# Acynchronous mode example
import asyncio
import sys
from async_stepper import AsyncStepper

# Motor side: 
# - Positive - we distance the module and the engine
# - Negative - we get closer

# Motor Right (Looking at the direction of the usb): 
# - Positive - CCW
# - Negative - CC

# Motor Left (Looking at the direction of the usb): 
# - Positive - CC
# - Negative - CCW

async def main_new(a):
    
    motorS = AsyncStepper(2048, 21, 26, 16, 20)
    motorS.set_speed(30)
    b=int(a*67.114)
    await motorS.step(b)

    motorS.stop()
    await asyncio.sleep(0.5)
    
def sideways(a):
    asyncio.run(main_new(a))


def function_that_do_anything():
	insert()
	time.sleep(5)
	test_keyboard()
	remove()
	remove()

if __name__ == "__main__":
    sideways(0)
    insert()
    
    time.sleep(5)
    test_keyboard()
    
    remove()
    remove()
    
    input("Notice the USB really disconnected")
