from time import sleep
import time


import VL53L1X

tof = VL53L1X.VL53L1X(i2c_bus=1, i2c_address=0x29)
tof.open()

# Settings

focusROI = VL53L1X.VL53L1xUserRoi(0, 0, 15, 15) # Focus
wideROI = VL53L1X.VL53L1xUserRoi(6, 9, 9, 6) # wide
tof.set_timing_budget(43000)
tof.set_user_roi(focusROI) 

def gamemode(num):
	if num == 0:
		tof.set_timing_budget(200000) # 200ms Max, Hardcore
	if num == 1:
		tof.set_timing_budget(42000) # 42ms Default, Light
		#tof.set_timing_budget(200000) # 200ms Max, Hardcore
	if num == 2:
		#tof.set_timing_budget(33000) # 33ms Mid, min for all ranges
		tof.set_timing_budget(200000) # 200ms Max, Hardcore
		
# and tof.get_range_status_string() says why you get -1 in measurement

print('Distance Measurement In Progress')
time.sleep(1)

def measure_not_adaptive():  
	dist = tof.get_distance()
	if dist == -1:
		return None
	return dist / 10 # It is in mm, we need to convert
	
	
def measure_5():
	return sum([dist for dist in [measure() for i in range(5)] if dist is not None]) / 5
	
def measure_naive():
	dist = tof.get_distance()
	if dist == -1:		
		return None
	return dist / 10 # It is in mm, we need to convert
	
	
def measure_focus_adaptive_replace_w_150():
	def read(i, budget, roi_name):
		dist = tof.get_distance()
		tof.set_timing_budget(budget)
		if roi_name == 'wide':
			tof.set_user_roi(wideROI)
		if roi_name == 'focus':
			tof.set_user_roi(focusROI)
			
		ok = dist != -1 and dist != 0
		print(f'attempt: {i}, budget:{budget/1000:.0f}ms, ROI:{roi_name}, dist:{dist/10}')
		return dist
	
	dist = read(1, 43000, 'focus')
	if dist == -1 or dist == 0:
		dist = read(1, 200000, 'focus')
	tof.set_timing_budget(43000)
	tof.set_user_roi(focusROI)
	if dist == -1:		
		return 150
	return dist / 10 # It is in mm, we need to convert
		
	
def measure_adaptive():
	def read(i, budget, roi_name):
		dist = tof.get_distance()
		tof.set_timing_budget(budget)
		if roi_name == 'wide':
			tof.set_user_roi(wideROI)
		if roi_name == 'focus':
			tof.set_user_roi(focusROI)
			
		ok = dist != -1 and dist != 0
		print(f'attempt: {i}, budget:{budget/1000:.0f}ms, ROI:{roi_name}, dist:{dist/10}')
		return dist
	
	dist = read(1, 43000, 'focus')
	if dist == -1 or dist == 0:
		dist = read(1, 200000, 'wide')
	if dist == -1 or dist == 0:
		dist = read(1, 43000, 'wide')
	if dist == -1 or dist == 0:
		dist = read(1, 30000, 'focus')
	tof.set_timing_budget(43000)
	tof.set_user_roi(focusROI)
	if dist == -1:		
		return None
	return dist / 10 # It is in mm, we need to convert
	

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

def test_measure():
	measure_start()
	#gamemode(1)
	print(measure_adaptive())
	measure_stop()

def measure_start(num=0):
	tof.start_ranging(num)  
					  # Start ranging
                      # 0 = Unchanged
                      # 1 = Short Range
                      # 2 = Medium Range
                      # 3 = Long Range
	
def measure_stop():
	tof.stop_ranging()
	

def get_range_status_string():
	return tof.get_range_status_string()
	
	
#measure_start()
test_measure()
#measure_stop()
	
	
