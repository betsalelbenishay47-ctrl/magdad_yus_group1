import time
import math
import sys,tty,os,termios

from hidpi import Keyboard, Mouse
from hidpi.keyboard_keys import *
from hidpi.mouse_buttons import *

ky=[0,0,0]

def getkey():
    old_settings = termios.tcgetattr(sys.stdin)
    tty.setcbreak(sys.stdin.fileno())
    try:
        while True:
            b = os.read(sys.stdin.fileno(), 3)
            ky[0]=b[0]
            #print(b[0])
            if len(b) >= 2:
                 ky[1]=b[1]
            else:
                 ky[1]=0
            if len(b) == 3:
                 #print(b[0],b[1],b[2])                
                 ky[2]=b[2]
                 return 0
            else:
                 ky[2]=0
                 return b[0]
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)

def test_keyboard():
    print("Testing keyboard...")
    time.sleep(1)
    Keyboard.send_text("Hello, this is a kezboard and a mouse example bz PC USB Projects!", delay=0.1)
    time.sleep(1)

    Keyboard.send_key(0, KEY_SPACE, hold=1)
    time.sleep(1)
    Keyboard.hold_key(0, KEY_PERIOD)
    time.sleep(1)
    Keyboard.release_keys()
    Keyboard.send_text("   Zour mouse cursor is making a full circle...", delay=0.1)
    time.sleep(1)

def test_finished():
    print("Testing keyboard...")
    time.sleep(1)
    Keyboard.hold_key(0, KEY_PERIOD)
    time.sleep(1)
    Keyboard.release_keys()
    Keyboard.send_text("   All done.", delay=0.1)
    time.sleep(1)

def test_mouse():
    print("Testing mouse...")
    time.sleep(1)
    
    radius = 6
    
    for angle in range(0, 360, 1):
        x = int(radius * math.cos(math.radians(angle)))
        y = int(radius * math.sin(math.radians(angle)))
        Mouse.move(x, y)
        time.sleep(0.01)
    
if __name__ == "__main__":
   while True:
       k=getkey()
       ch=chr(k)
       keycode = Keyboard.char_to_keycode(ch)
       if keycode:
           if ch.isupper():
                Keyboard.send_key(KEY_LEFT_SHIFT, keycode)
           else:
                Keyboard.send_key(0, keycode)
           #if k==1:
           #     if 
       if k==9:
           Keyboard.send_key(0, KEY_TAB)
       if k==10:
           Keyboard.send_key(0, KEY_ENTER)
       if k==127:
           Keyboard.send_key(0, KEY_BACKSPACE)
       if k==27:
           quit()
       else:
           print(ky[0],ky[1],ky[2])
           if ky[0]==27:
               if ky[1]==91:
                   if ky[2]==65:
                        Keyboard.send_key(0, KEY_UP) 
                   if ky[2]==66:
                        Keyboard.send_key(0, KEY_DOWN) 
                   if ky[2]==68:
                        Keyboard.send_key(0, KEY_LEFT) 
                   if ky[2]==67:
                        Keyboard.send_key(0, KEY_RIGHT) 
                   if ky[2]==51:
                        Keyboard.send_key(0, 83) 

                  
   # test_keyboard()
   # test_mouse()
   # test_finished()
   # print("Tested")
