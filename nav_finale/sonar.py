import RPi.GPIO as GPIO
from time import sleep
import time
import inspect

for frame_info in inspect.stack():
    if "importlib" not in frame_info.filename and frame_info.filename != __file__:
        print(f"Imported by: {frame_info.filename} at line {frame_info.lineno}")
        break

trig = 21
echo = 0

def measure():
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(trig, GPIO.OUT)
    GPIO.setup(echo, GPIO.IN)

    GPIO.output(trig, False)
    time.sleep(2e-6)
    GPIO.output(trig, True)
    time.sleep(10e-6)
    GPIO.output(trig, False)
    
    pulse_start = None
    pulse_end = None
    measure_start = time.time()

    while GPIO.input(echo) == 0:
        pulse_start = time.time()
        if(pulse_start - measure_start > 1.01):
            time.sleep(0.1)
            return None        

    measure_start = time.time()
    while GPIO.input(echo) == 1:
        pulse_end = time.time()
        if(pulse_end - measure_start > 1.01):
            time.sleep(0.1)
            return None   


    if pulse_start is None or pulse_end is None:
        return None
    
    
    duration = pulse_end - pulse_start
    distance = duration * 17150
    distance = round(distance, 2)

    GPIO.cleanup()
    # print(f'Duration: {duration}')
    # print(f'Distance Cm:{distance}')

    return distance


def measure_adaptive_0():
    time.sleep(0.1)
    d = measure()

    if d is None or d > 70:
        d = measure()

    

    if d is None or d > 70:
        d = measure()
	
    if d is None:
        return 100
	
    if d < 7:
        return None

    if d > 70:
        return 100
    
    return d


def measure_adaptive():
    dists = [measure_adaptive_0() for i in range(7)]
    print(f'Distances: {dists}')
    new_dists =[dist for dist in dists if dist is not None]
    
    if len(new_dists)==0:
        return 100
    new_dists = sorted(new_dists)
    print(f'sorted Distances: {new_dists}')
    return new_dists[len(new_dists)//2]
