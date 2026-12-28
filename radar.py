from time import sleep
import time

import board

import adafruit_vl53l1x

trig = 4
echo = 14

print('Distance Measurement In Progress')
#GPIO.output(trig, False)

#print('WARMUP')

i2c = board.I2C()  
vl53 = adafruit_vl53l1x.VL53L1X(i2c)
vl53.distance_mode = 1
vl53.timing_budget = 50
vl53.start_ranging()
time.sleep(1)

def measure(): 
	while not vl53.data_ready:
		continue
	dist = vl53.distance
	vl53.clear_interrupt()
	return dist
	
	
	
def measure_y(x):
	mid = int(x/2)
	dists = []
	counter = x
	while counter > 0:
		dists.append(measure())
		print(dists)
		counter -= 1
	dists.sort()
	return (dists[mid - 1] + dists[mid]+dists[mid + 1])/3, dists
	
