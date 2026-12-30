from radar_new import *
from move_matal import MatalStepper
import time
import sys
import numpy as np
import matplotlib.pyplot as plt

STEPS_PER_ITER = 5
ANGLE_PER_STEP = 0.9
MEASURES_PER_MEASURE = 3
ACCPETABLE_NONES = 2

matal_stepper = MatalStepper()
step = matal_stepper.step
get_motor_delay = matal_stepper.get_motor_delay


def my_measure():
	# uses the measure function, but measures a couple of times s.t if
	# we get a couple of nones, we still output the reasonable result
	# Which is the average of the other not nones measurements
	dists = []
	dists_status = []
	for i in range(MEASURES_PER_MEASURE):
		dists.append(measure_focus_adaptive_replace_w_150())
		dists_status.append(get_range_status_string())
	
	print(f'dists: {dists}')
	print(f'dists status: {dists_status}')
	
	dists_cnt = 0
	for i in range(MEASURES_PER_MEASURE):
		 if dists[i] is None:
			 dists_cnt += 1
			 
	if dists_cnt <= ACCPETABLE_NONES:
		ls = [dist for dist in dists if dist is not None]
		return (sum(ls)/len(ls))
	if dists_cnt > ACCPETABLE_NONES:
		return None

def find_min_across_theta(theta):
	# finds the minimum distance from the matal
	# when moving the stepper theta,
	# returnes to it's place once finished measuring
	counter = 0
	steps = 0
	dists_glo = []
	measure_start()
	gamemode(0)
	while counter < theta:
		step(STEPS_PER_ITER)
		steps += STEPS_PER_ITER
		cur_dist = my_measure()
		
		counter += ANGLE_PER_STEP * STEPS_PER_ITER
		time.sleep(get_motor_delay())
		dists_glo.append(cur_dist)
		#print(f'Current Angle: {counter}, Current Dist: {cur_dist}, List of Dists: {lst}')
		print(f'Current Angle: {counter}, Current Dist: {cur_dist}, Status: {get_range_status_string()}:')
		
	step(-steps)
	measure_stop()
	return min(dists_glo)
	
def find_first_and_last_theta(theta):
	# NOT UPDATED AND NOT WORKING
	# finding the first distance, then moving theta, then measuring
	# the distance after it.
	counter = 0
	ini_dist = measure_y(nm)
	while counter < theta:
		step(STEPS_PER_ITER)
		steps += STEPS_PER_ITER
		counter +=  ANGLE_PER_STEP * STEPS_PER_ITER
		print(f'Current Angle: {counter}')
		
	end_dist = measure_y(nm)	
	while counter > 0:
		step(-STEPS_PER_ITER)
		steps -= STEPS_PER_ITER
		counter -=  ANGLE_PER_STEP * STEPS_PER_ITER
		print(f'Current Angle: {counter}')
		
	return ini_dist, end_dist
	
def find_jumps_edges_background(theta):	
	# finds the distance from the edges.
	global STEPS_PER_ITER
	counter = 0
	steps = 0
	dists = []
	angles = []
	measure_start()
	downsize = False
	while counter < theta:
		step(STEPS_PER_ITER)
		cur_dist = my_measure()
		angles.append(counter)
		dists.append(cur_dist)
		#if cur_dist is None and downsize is False:
		#	STEPS_PER_ITER /= 5
		#	downsize = True
		#if cur_dist is not None and downsize is True:
		#	STEPS_PER_ITER *= 5
		#	#downsize = False
		steps += STEPS_PER_ITER
		counter += ANGLE_PER_STEP * STEPS_PER_ITER
		print(f'Current Angle: {counter}, Current Dist: {cur_dist}')
	step(-steps)
	
	measure_stop()
	
	# Need to reverse list if we get left to right
	ls = [dist for dist in dists if dist is not None]
	return find_jumps_edges_background_method(ls)

	
def find_jumps_edges_background_method(lst):
	def distance_from_edges(r, angles):
		N = len(r)
		#gaurd_cells = 1
		#data_cells = 2
		detect_factor = 2
		theta_zero = np.argmin(r)
		left_detection_index = 0
		right_detection_index = N-1

		for i in range(theta_zero):
			if detect_big_change(r, angles, i, theta_zero, detect_factor):
				left_detection_index = i+1
		for i in range(theta_zero, N-1):
			print(i)
			#print(theta_zero)
			if detect_big_change(r, angles, i, theta_zero, detect_factor):
				right_detection_index = i-1
				return r[left_detection_index], r[right_detection_index], left_detection_index, right_detection_index

		if left_detection_index == 0:
			for i in range(theta_zero):
				if r[i]<40:
					left_detection_index = i
					i=N

		if right_detection_index == N-1:
			for i in range(theta_zero, N-1):
				if r[i]<40:
					right_detection_index = i
					print(i)
					i=N

		return r[left_detection_index], r[right_detection_index], left_detection_index, right_detection_index

	def detect_big_change(r, angles, i, theta_zero, detect_factor):
		delta_angle = abs(angles[theta_zero] - angles[theta_zero - 1])
		if i <= (theta_zero-2):
			diff = (r[i]-r[i+1])
			ref = (r[i+1]-r[i+2])

		elif i >= (theta_zero+2):
			diff = (r[i] - r[i-1])
			ref = (r[i-1] - r[i-2])

		else:
			return False
		if (abs(diff) > abs(detect_factor * ref)) and (abs(ref)>2) and (diff*ref>0) and (diff/delta_angle>2):
			print(diff)
			return True
		return False
		
	ldi, rdi = distance_from_edges(lst)
	print(lst)
	return lst[ldi], lst[rdi]	
		
		
	
def test_cfar():
	# all the measurement from different places, left edge dist, and right edge dist and min dist are in the telegram.


	angles1 = [4.5, 9.0, 13.5, 18.0, 22.5, 27.0, 31.5, 36.0, 40.5, 45.0,   49.5, 54.0, 58.5, 63.0, 67.5, 72.0, 76.5, 81.0, 85.5, 90.0, 94.5, 99.0, 103.5, 108.0, 112.5, 117.0, 121.5, 126.0, 130.5]
	dists1 = [96.86666666666667, 98.16666666666667, 89.16666666666667, 46.36666666666667, 34.13333333333333, 30.2,	 27.400000000000002, 25.633333333333336, 24.633333333333336, 23.666666666666668, 22.866666666666664, 22.099999999999998,	 21.900000000000002, 21.566666666666666, 21.366666666666664, 21.399999999999995, 22.333333333333332, 23.133333333333336, 30.3, 69.46666666666667, 72.83333333333333, 74.73333333333333, 77.3, 79.53333333333335, 83.93333333333334, None, 100.5,		 None, 113.5] 
	angles2 = [4.5, 9.0, 13.5, 18.0, 22.5, 27.0, 31.5, 36.0, 40.5, 45.0, 49.5, 54.0, 58.5, 63.0, 67.5, 72.0, 76.5, 81.0, 85.5, 90.0,    94.5, 99.0, 103.5, 108.0, 112.5, 117.0, 121.5, 126.0, 130.5]
	dists2 = [96.46666666666665, 82.13333333333333, 45.4, 38.43333333333333,  34.733333333333334, 30.666666666666668, 27.3, 25.233333333333334,    24.2, 23.166666666666668, 22.2, 22.066666666666666, 21.7, 21.2,   21.133333333333336, 20.833333333333332, 22.2, 23.0, 28.3,  88.16666666666667, 90.66666666666667, 114.0, 150.0, 150.0,  150.0, 150.0, 150.66666666666666, 150.0, 161.53333333333333]
	angles3 = [  1.8, 3.6, 5.4, 7.2, 9.0, 10.8, 12.6, 14.4, 16.2, 18.0,19.8, 21.6, 23.4, 25.2, 27.0, 28.8, 30.6, 32.4, 34.2, 36.0, 37.8, 39.6, 41.4, 43.2, 45.0, 46.8, 48.6, 50.4, 52.2, 54.0,  55.8, 57.6, 59.4, 61.2, 63.0, 64.8, 66.6, 68.4, 70.2, 72.0, 73.8, 75.6, 77.4, 79.2, 81.0, 82.8, 84.6, 86.4, 88.2, 90.0,91.8, 93.6, 95.4, 97.2, 99.0, 100.8, 102.6, 104.4, 106.2,108.0, 109.8, 111.6, 113.4, 115.2, 117.0, 118.8, 120.6,122.4, 124.2, 126.0, 127.8, 129.6, 131.4]
	dists3 = [ 94.6, 96.0333, 96.7667, 87.3667, 79.1, 60.2667, 47.5333, 44.4667, 41.0333, 38.3333, 36.3333, 34.8,34.1, 32.0667, 29.8333, 28.9667, 27.6, 26.5333, 25.8333, 25.1333, 24.7667, 24.1333, 23.7333, 23.6,23.0667, 22.8667, 22.1333, 22.0667, 21.9667, 21.2667,22.8, 21.9, 21.9333, 21.4333, 21.2, 21.1333,20.6667, 21.0, 20.9333, 21.1, 21.1333, 22.0333,  22.5333, 22.8333, 22.8, 24.0667, 25.3333, 30.2333, 57.4, 86.1, 89.9667, 89.8333, 93.2, 94.3,112.7, 133.2333, 150.0, 116.5333, 150.0, 150.0,150.0, 150.0, 150.0, 150.0, 150.0, 150.0, 150.0, 150.0, 149.7667, 160.4667, 150.0, 150.0]
	angles4 = [  4.5, 9.0, 13.5, 18.0, 22.5, 27.0, 31.5, 36.0,40.5, 45.0, 49.5, 54.0, 58.5, 63.0, 67.5, 72.0,76.5, 81.0, 85.5, 90.0, 94.5, 99.0, 103.5,108.0, 112.5, 117.0, 121.5]
	dists4 = [96.3667, 99.3667, 93.7, 50.8, 35.3333, 29.6333,  27.3667, 25.4333, 24.0333, 23.2667, 22.4667, 21.7, 21.6333, 21.2333, 20.7333, 20.9333,  22.1333, 22.6667, 25.5667, 72.9, 112.0, 130.7333, 150.0, 150.0, 150.0, 150.0, 150.0]

	angles5 = [
    4.5, 9.0, 13.5, 18.0, 22.5, 27.0, 31.5, 36.0,
    40.5, 45.0, 49.5, 54.0, 58.5, 63.0, 67.5, 72.0,
    76.5, 81.0, 85.5, 90.0, 94.5, 99.0, 103.5,
    108.0, 112.5, 117.0, 121.5, 126.0, 130.5
    ]
	dists5 = [
    25.8667, 21.3, 21.1333, 20.4333, 21.1333,
    21.8333, 21.4333, 22.9667, 23.7333, 24.7667,
    25.5667, 27.3, 29.5667, 32.2333, 150.0,
    150.0, 152.5, 150.0, 150.0, 150.0,
    235.4, 150.0, 150.0, 200.6333, 176.3,
    150.0, 150.0, 184.0333, 174.8667
    ]
	dists6 = [
    83.0,
    23.96666666666667,
    21.866666666666664,
    20.900000000000002,
    20.733333333333334,
    21.433333333333334,
    22.233333333333334,
    21.733333333333334,
    22.7,
    23.833333333333332,
    25.099999999999998,
    25.96666666666667,
    27.599999999999998,
    29.96666666666667,
    33.300000000000004,
    150.0,
    118.39999999999999,
    155.73333333333332,
    150.0,
    150.0,
    150.0,
    150.0,
    180.46666666666667,
    150.0,
    194.4,
    174.63333333333333,
    186.29999999999998
    ]
	angles6 = [
    0, 4.5, 9.0, 13.5, 18.0, 22.5, 27.0, 31.5,
    36.0, 40.5, 45.0, 49.5, 54.0, 58.5, 63.0,
    67.5, 72.0, 76.5, 81.0, 85.5, 90.0, 94.5,
    99.0, 103.5, 108.0, 112.5, 117.0, 121.5
    ]
	dists7 = [
    101.83333333333333,
    109.06666666666666,
    95.96666666666665,
    28.099999999999998,
    22.666666666666668,
    21.166666666666668,
    20.5,
    20.7,
    19.933333333333334,
    20.0,
    20.099999999999998,
    19.900000000000002,
    20.7,
    21.7,
    21.5,
    22.633333333333336,
    23.266666666666666,
    24.733333333333334,
    26.133333333333336,
    28.233333333333334,
    111.96666666666665,
    90.53333333333335,
    150.0,
    152.73333333333332,
    150.0,
    169.5,
    150.0
    ]

	angles7 = [
    0, 4.5, 9.0, 13.5, 18.0, 22.5, 27.0,
    31.5, 36.0, 40.5, 45.0, 49.5, 54.0,
    58.5, 63.0, 67.5, 72.0, 76.5, 81.0,
    85.5, 90.0, 94.5, 99.0, 103.5, 108.0,
    112.5, 117.0, 121.5
    ]
	def do(angles, dists):
		ls = [dist for dist in dists if dist is not None]
		zipped = [(angle,dist) for angle,dist in zip(angles,dists) if dist is not None]
		
		x, y = zip(*zipped)
		
		plt.plot(x, y, marker='o')
		plt.title('measurement')
		plt.savefig('plot_4.png')
		return ls
		
	ret = do(angles4, dists4)
	
	return find_jumps_edges_background_method(ret)
	
if __name__ == '__main__':
	#print(f'Min Dist: {find_min_across_theta(int(sys.argv[1]),3)}')
	print(f'Edges Distane {find_jumps_edges_background(int(sys.argv[2]))}')
	#print(test_cfar())
