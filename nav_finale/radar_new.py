from time import sleep
import time


import VL53L1X

tof = VL53L1X.VL53L1X(i2c_bus=1, i2c_address=0x29)
tof.open()

# Settings
focusROI = VL53L1X.VL53L1xUserRoi(0, 0, 15, 15) # Focus
wideROI = VL53L1X.VL53L1xUserRoi(6, 9, 9, 6) # wide ROI, want to change the numbers talk to Ilayee
tof.set_user_roi(focusROI) 

# Mostly irrreleveant funcion, higher budget is higher accuracy and larger range.
def gamemode(num):
	if num == 0:
		tof.set_timing_budget(200000) # 200ms Max, Hardcore
	if num == 1:
		#tof.set_timing_budget(42000) # 42ms Default, Light
		tof.set_timing_budget(200000) # 200ms Max, Hardcore
	if num == 2:
		#tof.set_timing_budget(33000) # 33ms Mid, min for all ranges
		tof.set_timing_budget(200000) # 200ms Max, Hardcore
		
# and tof.get_range_status_string() says why you get -1 in measurement

# Warmup
print('Distance Measurement In Progress')
time.sleep(1)

# does not have fallback if none, just returns none
def measure_naive():
	dist = tof.get_distance()
	if dist == -1:		
		return None
	return dist / 10 # It is in mm, we need to convert

# returns avg of non nones from measure naive
def measure_5():
	return sum([dist for dist in [measure_naive() for i in range(5)] if dist is not None]) / 5
	
# a measure method which increases ranges and ROI if we get signal fail
def measure_adaptive():
	# a method which measures, adjusts the parameters of the matal for different ranges and accuracies
	# prints errors and statictics about the measurement and parameters
	def read(i, budget, roi_name):
		dist = tof.get_distance()
		tof.set_timing_budget(budget)
		if roi_name == 'wide':
			tof.set_user_roi(wideROI)
		if roi_name == 'focus':
			tof.set_user_roi(focusROI)
		ok = dist != -1 and dist != 0
		problem_description = tof.get_range_status_string()
		problem_code = tof.get_range_status()
		print(f'attempt: {i}, budget:{budget/1000:.0f}ms, ROI:{roi_name}, dist:{dist}, fail reason:{problem_description}, {problem_code}')
		# new fix, I saw that the matal does not work when suddenly
		# receveing the error NO UPDATE and then a consistent SIGNAL_FAIL
		# So I want to activate and deactive it
		if problem_description == 'Signal FaiL' or problem_code == 2 or problem_description == 'No Update' or problem_code == 7:
			measure_stop()
			tof.close()
			print('Matal Rebooted')
			time.sleep(0.01)
			tof.open()
			measure_start()
		
		return dist
	
	dist = read(1, 43000, 'focus')
	if dist == -1 or dist == 0:
		dist = read(2, 43000, 'wide')
	if dist == -1 or dist == 0:
		dist = read(3, 200000, 'wide')
		
	# return to the default setting
	tof.set_timing_budget(43000)
	tof.set_user_roi(focusROI)
	if dist == -1:		
		return None
	return dist / 10 # It is in mm, we need to convert
	

# test I use to measure once
def test_measure():
    measure_start()
    #gamemode(0)
    n=measure_adaptive()
    measure_stop()
    print(n)
    return n

# use in order to starting measuring with the matal
def measure_start(num=0):
	tof.start_ranging(num)  
					  # Start ranging
                      # 0 = Unchanged
                      # 1 = Short Range
                      # 2 = Medium Range
                      # 3 = Long Range
	
	
# close the measurement
def measure_stop():
	tof.stop_ranging()
	
# get range status string generally
def get_range_status_string():
	return tof.get_range_status_string()
	
	
#measure_start()
#test_measure()
#measure_stop()
	
	
