import RPi.GPIO as GPIO
from time import sleep
import time

trig = 4
echo = 14

print('Distance Measurement In Progress')
#GPIO.output(trig, False)

#print('WARMUP')

def measure():
	GPIO.setmode(GPIO.BCM)
	GPIO.setup(trig,GPIO.OUT)
	GPIO.setup(echo,GPIO.IN)
	
	GPIO.output(trig, False)
	time.sleep(2e-6)
	GPIO.output(trig, True)
	time.sleep(10e-6)
	GPIO.output(trig, False)
	while GPIO.input(echo)==0:
		pulse_start = time.time()
	while GPIO.input(echo)==1:
		pulse_end = time.time()	
		
	duration= pulse_end - pulse_start 
	distance = duration * 17150
	distance = round(distance, 2)
	
	GPIO.cleanup()
	#print(f'Duration: {duration}')
	#print(f'Distance Cm:{distance}')
	
	return distance
	
def measure_y(x):
	mid = int(x/2)
	dists = []
	counter = x
	while counter > 0:
		dists.append(measure())
		counter -= 1
		
	dists.sort()
	return (dists[mid - 1] + dists[mid]+dists[mid + 1])/3, dists
	
