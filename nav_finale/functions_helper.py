from sonar import *
from move_matal import MatalStepper
import time
import sys
import numpy as np
import matplotlib.pyplot as plt
import math

STEPS_PER_ITER = 5
ANGLE_PER_STEP = 0.9
MEASURES_PER_MEASURE = 3
ACCPETABLE_NONES = 2
from stepper_call import *
#matal_stepper = MatalStepper()
step = matal_stepper.step
matal_move_angle = matal_stepper.move_angle
get_motor_delay = matal_stepper.get_motor_delay


def measure_lite():
    d = measure_adaptive()
    if d is None:
        return measure_adaptive()
    return d


def measure_heavy():
    # uses the measure function, but measures a couple of times s.t if
    # we get a couple of nones, we still output the reasonable result
    # Which is the average of the other not nones measurements
    dists = []
    dists_status = []
    for i in range(MEASURES_PER_MEASURE):
        dists.append(measure_adaptive())
        dists_status.append(get_range_status_string())

    print(f'dists: {dists}')
    print(f'dists status: {dists_status}')

    dists_cnt = 0
    for i in range(MEASURES_PER_MEASURE):
        if dists[i] is None:
            dists_cnt += 1

    if dists_cnt <= ACCPETABLE_NONES:
        ls = [dist for dist in dists if dist is not None]
        return sum(ls) / len(ls)
    if dists_cnt > ACCPETABLE_NONES:
        return None


def find_first_and_last_theta(theta):
    # NOT UPDATED AND NOT WORKING
    # finding the first distance, then moving theta, then measuring
    # the distance after it.
    counter = 0
    ini_dist = measure_y(nm)
    while counter < theta:
        step(STEPS_PER_ITER)
        steps += STEPS_PER_ITER
        counter += ANGLE_PER_STEP * STEPS_PER_ITER
        print(f'Current Angle: {counter}')

    end_dist = measure_y(nm)
    while counter > 0:
        step(-STEPS_PER_ITER)
        steps -= STEPS_PER_ITER
        counter -= ANGLE_PER_STEP * STEPS_PER_ITER
        print(f'Current Angle: {counter}')

    return ini_dist, end_dist


def find_r_min(theta):
    # This covers from the initial matal pos, left theta degress
    # finds the distance from the edges.
    global STEPS_PER_ITER
    counter = 0
    steps = 0
    dists = []
    # measure_start()

    while counter < theta:
        step(STEPS_PER_ITER)
        cur_dist = measure_lite()
        dists.append(cur_dist)
        steps += STEPS_PER_ITER
        counter += ANGLE_PER_STEP * STEPS_PER_ITER
        print(f'Current Angle: {counter}, Current Dist: {cur_dist}')

    # return to originl position
    # measure_stop()
    new_dists = [dist for dist in dists if dist is not None]
    min_dist = min(new_dists)
    print(f'min dist measured r_min{min_dist}')
    return min_dist


def find_min_and_edges(theta):
    # finds the distance from the edges.
    global STEPS_PER_ITER
    counter = 0
    steps = 0
    dists = []
    angles = []
    # measure_start()
    downsize = False

    # setting the angles to be more left of the computer, beyond any edges
    matal_move_angle(-theta / 2)
    # now scanning from left of the computer
    while counter < theta:
        step(STEPS_PER_ITER)
        cur_dist = measure_lite()
        angles.append(counter)
        dists.append(cur_dist)
        # if cur_dist is None and downsize is False:
        #	STEPS_PER_ITER /= 5
        #	downsize = True
        # if cur_dist is not None and downsize is True:
        #	STEPS_PER_ITER *= 5
        #	#downsize = False
        steps += STEPS_PER_ITER
        counter += ANGLE_PER_STEP * STEPS_PER_ITER
        print(f'Current Angle: {counter}, Current Dist: {cur_dist}')

    # return to originl position
    matal_move_angle(-theta / 2)

    # measure_stop()
    zipped = [(angle, dist) for angle, dist in zip(angles, dists) if dist is not None]
    new_angles = []
    new_dists = []
    for i in zipped:
        new_angles.append(i[0])
        new_dists.append(i[1])

    return find_jumps_edges_background_method(new_dists, new_angles)

STEPS_PER_ITER_GO_AROUND = 5
def go_around(theta):
    # finds the distance from the edges.
    global STEPS_PER_ITER_GO_AROUND
    counter = -theta/2
    steps = 0
    dists = []
    angles = []
    # measure_start()
    downsize = False

    # setting the angles to be more left of the computer, beyond any edges
    matal_move_angle(-theta / 2)
    # now scanning from left of the computer
    while counter < theta/2:
        step(STEPS_PER_ITER_GO_AROUND)
        cur_dist = measure_lite()
        angles.append(counter)
        dists.append(cur_dist)
        # if cur_dist is None and downsize is False:
        #	STEPS_PER_ITER /= 5
        #	downsize = True
        # if cur_dist is not None and downsize is True:
        #	STEPS_PER_ITER *= 5
        #	#downsize = False
        steps += STEPS_PER_ITER_GO_AROUND
        counter += ANGLE_PER_STEP * STEPS_PER_ITER_GO_AROUND
        print(f'Current Angle: {counter}, Current Dist: {cur_dist}')

    # return to originl position
    matal_move_angle(-theta / 2)

    # measure_stop()
    zipped = [(angle, dist) for angle, dist in zip(angles, dists) if dist is not None]
    new_angles = []
    new_dists = []
    for i in zipped:
        new_angles.append(i[0])
        new_dists.append(i[1])
    print("go around", new_angles)
    print(new_dists)
    md, mi = min_five(dists)
    print(md, mi)
    delta_theta = new_angles[mi] 
    print(new_angles[mi],  delta_theta, "!!!!!!!!!!!!!!!!!!!!!")
    x,y = find_jumps_edges_background_method(new_dists, new_angles)
    return x, y, delta_theta

def min_five(dist_lst):
        cur = dist_lst[0] + dist_lst[1] + dist_lst[2] + dist_lst[3] + dist_lst[4]
        min_val = cur
        min_index = 2
        for i in range(5, len(dist_lst)):
            print("c", min_val)
            cur = cur + dist_lst[i] - dist_lst[i - 5]
            if cur < min_val:
                min_val = cur
                min_index = i - 2
        return min_val / 5, min_index


def find_jumps_edges_background_method(dist_lst, angle_lst):
    def distance_from_edges(r, angles):
        N = len(r)
        # gaurd_cells = 1
        # data_cells = 2
        detect_factor = 2
        theta_zero = np.argmin(r)
        left_detection_index = 0
        right_detection_index = N - 1

        for i in range(theta_zero):
            if detect_big_change(r, angles, i, theta_zero, detect_factor):
                left_detection_index = i + 1
        for i in range(theta_zero, N - 1):
            print(i)
            # print(theta_zero)
            if detect_big_change(r, angles, i, theta_zero, detect_factor):
                right_detection_index = i - 1
                return r[left_detection_index], r[right_detection_index], left_detection_index, right_detection_index

        if left_detection_index == 0:
            for i in range(theta_zero):
                if r[i] < 40:
                    left_detection_index = i
                    i = N

        if right_detection_index == N - 1:
            for i in range(theta_zero, N - 1):
                if r[i] < 40:
                    right_detection_index = i
                    print(i)
                    i = N

        return r[left_detection_index], r[right_detection_index], left_detection_index, right_detection_index

    def get_x_y(dist_lst, angle_lst):
        L = 35.5
        print("f")
        rd, rl, li, ri = distance_from_edges(dist_lst, angle_lst)
        md, mi = min_five(dist_lst)
        y = md
        print("h")

        theta_one = angle_lst[mi] - angle_lst[li]
        theta_two = angle_lst[ri] - angle_lst[mi]
        print(theta_one, theta_two)

        if theta_one > 80:
            theta_one = 80
        if theta_two > 80:
            theta_two = 80

        x1 = y * math.tan(math.radians(theta_one)) - L / 2
        x2 = L / 2 - y * math.tan(math.radians(theta_two))
        print(x1, x2)

        average_x = (x1 + x2) / 2
        print("D", average_x, y)
        return average_x, y

    def detect_big_change(r, angles, i, theta_zero, detect_factor):
        delta_angle = abs(angles[theta_zero] - angles[theta_zero - 1])
        if i <= (theta_zero - 2):
            diff = (r[i] - r[i + 1])
            ref = (r[i + 1] - r[i + 2])

        elif i >= (theta_zero + 2):
            diff = (r[i] - r[i - 1])
            ref = (r[i - 1] - r[i - 2])

        else:
            return False
        if (abs(diff) > abs(detect_factor * ref)) and (ref + diff > 0) and (diff / delta_angle > 2):
            print(diff)
            return True
        return False

    return get_x_y(dist_lst, angle_lst)


def test_cfar():
    def do(angles, dists):
        ls = [dist for dist in dists if dist is not None]
        zipped = [(angle, dist) for angle, dist in zip(angles, dists) if dist is not None]

        x, y = zip(*zipped)

        plt.plot(x, y, marker='o')
        plt.title('measurement')
        plt.savefig('plot_4.png')
        return ls

    ret = do(angles4, dists4)

    return find_jumps_edges_background_method(ret)


if __name__ == '__main__':
    # print(f'Min Dist: {find_min_across_theta(int(sys.argv[1]),3)}')
    print(f'Edges Distane {find_min_and_edges(130)}')
    # print(test_cfar())
