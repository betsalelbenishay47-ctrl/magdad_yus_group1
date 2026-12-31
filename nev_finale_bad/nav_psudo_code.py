from operator import truediv
from operator import truediv

import numpy as np

from ultralytics import YOLO
import time
import sys
import math
import cv2
import accurate_moving
import Laptop
import detect_angle
#import laptop_angles
#from sagi import square_detection
import move_matal
from nav_2_psuedo_code import rotate_car_large_angles, Circumvention
import radar_new as radar
#from radar_new import measure, measure_start, measure_stop
frame_x_size = 1280  # in pixals
frame_y_size = 720  # not the true numbers
safty_range_for_pixals = 20
dis_angle_vec = []
safty_distance = 20  # in cm
camera_angle = 0  # the angle of the camera relative to the car moving direction
dis_max_error = 2
angle_per_pixal = 0.1  # needs to be calculated might not be linear
car_x_val = 0
car_y_val = 0
car_angle = 0
total_num_of_computers = 0  # needs to add this


#Change from here
from ultralytics import YOLO
import cv2
import math
import matplotlib.pyplot as plt
from detect_angle import *
import copy
from Laptop import *
from accurate_moving import *
from calibrate_usb import *
import square_detection

car=accurate_moving.Vehicle()







list_of_laptop = []
list_of_last_recent_laptop = []
new_list_laptop = []
old_list_laptop = []
changes = 0

i = 0

edge_x1 = 400
edge_x2 = 0
new_edge_x1 = [0, 0]
new_edge_x2 = [0, 0]
down_line = 180
up_line = 20

############## Nav psudo code 2 - START #####################################


NUM_OF_STEPS = 8
accumulated_angle = 0
LAPTOP_LENGTH = 36
LAPTOP_WIDTH = 25
LENGTITUDE_GAP = 10
RIGHT_ANGLE = 90

def calculate_car_screen_angle(L1, L2, theta):
    global accumulated_angle
    accumulated_angle += theta
    print('calculate_car_screen_angle')
    L3 = math.sqrt(L1**2 + L2**2 - 2 * L1 * L2 * math.cos(theta))
    if L3 == 0:
        return 0
    alpha = math.asin(L2/L3 * math.sin(theta))
    return alpha

def Circumvention():
    # measuring L1
    matal_stepper = move_matal.MatalStepper()  # Matal class
    L1 = take_distance_messurment()
    # rotate angle THETA with the matal
    matal_stepper.step(NUM_OF_STEPS) #each step is 0.8 -> 7.2 degrees
    # measuring L2
    L2 = take_distance_messurment()
    car_screen_angle = calculate_car_screen_angle(L1, L2, accumulated_angle)

    turn_cw(RIGHT_ANGLE)
    distance = L1

    #turn_cw(car_screen_angle)
    move_front(LAPTOP_LENGTH / 2 + 2*LENGTITUDE_GAP)

    turn_cw(-RIGHT_ANGLE)
    move_front(2*LAPTOP_WIDTH+LENGTITUDE_GAP)

    turn_cw( -RIGHT_ANGLE)
    move_front(LAPTOP_LENGTH / 2 + LENGTITUDE_GAP)



############## Nav psudo code 2 - END #####################################


def initial_list_laptop(img, list_of_laptop, r=0, theta=0):
    global old_list_laptop, new_list_laptop, old_list_laptop, changes, list_of_last_recent_laptop
    global edge_x1, edge_x2, new_edge_x1, new_edge_x2, down_line, up_line
    # start webcam
    #cap = cv2.VideoCapture("240_cm_135.mp4")
    #cap.set(3, 640)
    #cap.set(4, 480)

    # model
    model = YOLO("yolo26n.pt")

    # object classes
    classNames = ["laptop"]
    #gfghfg
	
	
	
    
    
    if True:
        #success, img = cap.read()
        results = model(img, stream=True)
        # coordinates
        for re in results:
			
			
            boxes = re.boxes
            for box in boxes:
                # bounding box
                cls = int(box.cls[0])
                if cls == 63 or cls == 72 or cls == 62:
                    x1, y1, x2, y2 = box.xyxy[0]
                    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)  # convert to int values

                    down_line = int(abs(0.2 * (y1 - y2)))
                    if down_line < 15:
                        down_line = 15

                    # put box in cam
                    cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 255), 1)  # you are the hashood
                    detect_angle1 = True
                    if detect_angle1:
                        try:
                            edge_x1, edge_x2 = image_draw_corner_of_computer(img[(y1 - 5):(y1 + down_line), x1:x2],
                                                                             edge_x1, edge_x2)
                            # check if it is only noice
                            if new_edge_x1[0] == edge_x1:
                                new_edge_x1[1] += 1
                                if new_edge_x1[1] >= 20:
                                    edge_x1 = 400
                                    new_edge_x1[1] = 0
                            else:
                                new_edge_x1[0] = edge_x1
                            if new_edge_x2[0] == edge_x2:
                                new_edge_x2[1] += 1
                                if new_edge_x2[1] >= 20:
                                    edge_x2 = 0
                                    new_edge_x2[1] = 0
                            else:
                                new_edge_x2[0] = edge_x2
                        except:
                            edge_x1, edge_x2 = image_draw_corner_of_computer(img[(y1):(y1 + down_line), x1:x2], edge_x1,
                                                                             edge_x2)

                    center = (int((x1 + x2) / 2), int((y1 + y2) / 2))



                    #check if the center is the on computer
                    is_center_of_computer = False
                    if check_if_pixel_is_black(img[center[1] - 1][center[0] - 1]):
                        is_center_of_computer = True
					
                    # we add a new laptop
                    if is_it_new_laptop(img,list_of_laptop, center[0], center[1], x1, x2,r, theta) and is_it_new_laptop(img,list_of_last_recent_laptop, center[0], center[1], x1, x2,r, theta) and is_it_new_laptop(img,
                            new_list_laptop, center[0], center[1], x1, x2, r, theta):
                        new_list_laptop.append(Laptop(center[0], center[1], x1, x2, img,
                                                      0,0,detect_front(img[:, x1:x2])))
                    



                    else:
                        print(6767676)
                        old_list_laptop.append(Laptop(center[0], center[1], x1, x2, img,
                                                      detect_front(img[:, x1:x2])))

                    cv2.circle(img, center=(int((x1 + x2) / 2), int((y1 + y2) / 2)), radius=3, color=(0, 255, 0),
                               thickness=4)

                    # confidence
                    confidence = math.ceil((box.conf[0] * 100)) / 100

                    print("Confidence --->", confidence)
                    # class name
                    # object details
                    org = [x1, y1]
                    font = cv2.FONT_HERSHEY_SIMPLEX
                    fontScale = 1
                    color = (255, 0, 0)
                    thickness = 2

        if len(list_of_last_recent_laptop) == 0:
            changes = 6

        if changes > -1:
            list_of_last_recent_laptop = new_list_laptop + old_list_laptop
            for l in new_list_laptop:
                list_of_laptop.append(l)
            new_list_laptop = []
            old_list_laptop = []
            changes = 0
		
        if len(new_list_laptop) >= 1:
            changes += 1
            new_list_laptop = []
            old_list_laptop = []

        print("number of laptops at room --->", len(list_of_laptop))

        #cv2.imshow('Webcam', img)
        #if cv2.waitKey(1) == ord('q'):
         #   break


    return list_of_laptop


def laptop_angles(img, list_of_laptop, r=0, theta=0):
    try:
        list_of_laptop = initial_list_laptop(img, list_of_laptop, r, theta)
    except:
        return list_of_laptop
    return list_of_laptop





print(len(list_of_laptop))
for laptop in list_of_laptop:
    print(laptop.y_real_cm)
    print(laptop.is_front)


#To here

def take_distance_messurment():
    # take a messurment of the distance using the laser rangefinder
    dis = radar.measure_adaptive()
    if dis == None:
        dis = 0
    return dis



def move_front(x):
    car.move_forward(x)
    #car_x_val += x * np.cos(car_angle)
    #car_y_val += x * np.sin(car_angle)
    return 0

def turn_cw(theta):
	car.turn(2*theta)
	#car_angle += theta  strange behavior when uncommented

	return 0



def get_computers_mapping():
    num_of_computers = get_num_of_computers()
    photo = get_photo()
    loc = get_comp(photo)
    for i in range(num_of_computers):
        while (abs(loc[i] - frame_x_size / 2) > safty_range_for_pixals):
            turn_camera((loc[i] - frame_x_size / 2) * angle_per_pixal)  # might be minus that
            photo = get_photo()
            loc = get_comp(photo)
            dis = take_distance_messurment()
            dis_angle_vec.append((dis, camera_angle))

    return dis_angle_vec


# dis_angle_vector=get_num_of_computers()

def move_to_first_computer(vec):
    turn_car(vec[0][1])  # the second entry (angle) of the first computer
    move(vec[0][0] - safty_distance)
    vec = get_comp()
    while abs(vec[0][0] - frame_x_size / 2) > safty_range_for_pixals:
        turn_camera((vec[0][0] - frame_x_size / 2) * angle_per_pixal)  # might be minus that
    if abs(take_distance_messurment() - safty_distance) < dis_max_error:
        return True

    return False


def go_to_loc(x, y, safe_dis):
    safty = 0
    if safe_dis:
        safty = safty_distance

    m = (y - car_y_val) / (x - car_x_val)
    theta = np.atan(m) * 180 / np.pi  # might need to use the atan better because
    dis = np.sqrt((x - car_x_val) ** 2 + (y - car_y_val) ** 2)
    turn_cw(theta)
    move(dis - safty)
    return 0


def see_if_there_is_a_computer_there(x, y):
    m = (y - car_y_val) / (x - car_x_val)
    theta = np.atan(m) * 180 / np.pi  # might need to use the atan better because
    turn_camera(
        theta - car_angle - camera_angle)  # needed to get the relative angle out of the absolute angle, might be a minus sign there
    vec = get_comp()
    a = 0
    for i in vec:
        if abs(i[0] - frame_x_size / 2) < safty_range_for_pixals:
            a = 1
    if a == 1:
        return True
    else:
        return False


def move_car_to_comper(n, dis_angle_comp_vector):
    target_comp_dis, target_comp_angle = dis_angle_comp_vector[n]
    target_comp_x = target_comp_dis * np.cos(target_comp_angle * np.pi / 180)
    target_comp_y = target_comp_dis * np.sin(target_comp_angle * np.pi / 180)
    m = (target_comp_y - car_y_val) / (target_comp_x - car_x_val)
    # relative_angle=np.atan(m)*180/np.pi  #might need a better atan
    # turn_camera((relative_angle-camera_angle-car_angle)*np.pi/180)
    b = car_y_val - m * car_x_val
    a = 0
    sgn_x = np.sign(target_comp_x - car_x_val)
    sgn_y = np.sign(target_comp_y - car_y_val)
    x = 0
    y = 0
    for i in range(total_num_of_computers):
        if i != n:
            dis = dis_angle_comp_vector[i][0]
            angle = dis_angle_comp_vector[i][1]
            x = dis * np.cos(angle * np.pi / 180)
            y = dis * np.sin(angle * np.pi / 180)
            d = abs(m * x - y + b) / np.sqrt(m ** 2 + 1)

            if (((sgn_x == 1) and (x > car_x_val)) or ((sgn_x == -1) and (x < car_x_val))) and (
                    ((sgn_y == 1) and (y > car_y_val)) or ((sgn_y == -1) and (
                    y < car_y_val))):  # this checks if the abstracting object is in the right range (might be important for objects that are not in the range as a whole but a part of them is
                if d < safty_distance:
                    a = 1
                    break
    if a == 0:
        turn_cw(target_comp_angle - car_angle)  # might be minus that
        turn_camera(-camera_angle)
        how_much_to_drive = take_distance_messurment()
        move(how_much_to_drive - safty_distance)
        return 0
    if a == 1:
        turn_cw(target_comp_angle - car_angle)  # might be minus that
        x_safty = (y + x / m - b) / (m + 1 / m)
        y_safty = x_safty * m + b
        dis_untill_not_safe = np.sqrt((car_x_val - x_safty) ** 2 + (car_y_val - y_safty) ** 2)
        move(
            dis_untill_not_safe - safty_distance)  # might need to be not safe dis i dont know the x and y are the courdinates of the point when the hight meets the line
        turn_cw(90 * np.sign(m * x - y + b))  # might be minus that
        move(safty_distance)
        turn_cw(-90 * np.sign(m * x - y + b))  # might be minus that
        move(2 * safty_distance)
        turn_cw(-90 * np.sign(m * x - y + b))  # might be minus that
        move(safty_distance)
        turn_cw(90 * np.sign(m * x - y + b))  # might be minus that

        move_car_to_comper(n, dis_angle_comp_vector)  # in recursion so that if i see more computers
        return 0

##########################################################################
################################# scan ###################################
##########################################################################

def scan():
	
	
	
    # Ilayee addition
    matal_stepper = move_matal.MatalStepper()  # Matal class
    cv2.namedWindow("kk")
    

    # radar.measure_start(3)  # 0 = Unchanged
    # 1 = Short Range
    # 2 = Medium Range
    # 3 = Long Range
    radar.gamemode(0)  # Long range

    # step(float(sys.argv[1]))
    N = 120
    delta = 360 // N
    theta = list(range(0, N, delta))
    r = None
    theta = 0
    list_of_laptop = []
    cap = cv2.VideoCapture(2)
    time.sleep(1)
    cap.set(3, 1280)
    cap.set(4, 720)
    step_count=0
    while True:

        # Ilayee
        time.sleep(1)
        r = radar.test_measure()
        if r == None:
            r = 0
        theta = matal_stepper.get_theta()  # Get current theta, initial was 0
        print(f'Dist: {r}, Theta: {theta}')

        success, img = cap.read()
        #time.sleep(0.1)
        #time.sleep(2)
        list_of_laptop = initial_list_laptop(img, list_of_laptop, r, theta)
        #cv2.imshow("kk", img)
        #time.sleep(3)
        #.destroyWindow("kk")

        print(f'num of leptops is: {len(list_of_laptop)}')
        cv2.imshow("kk", img)
        if cv2.waitKey(1) == ord('q'):
            print(list_of_laptop)
        try:
            for l in list_of_laptop:
                print("r=", l.r)
                print("theta=", l.theta)
        except:
            pass
        # Ilayeee
        # move the stepper and after it adapt the theta angle, 0.9 * 6 deg
        matal_stepper.step(4)  # Each step is 0.9 degree
        step_count+=1
        if theta > 40:
            break
    # Ilayee
    for i in range(step_count):
        matal_stepper.step(-4)
    #radar.measure_stop()
    filter_list_of_laptop = []
    for laptop in list_of_laptop:
        if laptop.r != 0:
            filter_list_of_laptop.append(laptop)
    return filter_list_of_laptop

############################################################################
############################################################################
############################################################################


########################## center of laptop ################################

def center_of_laptop(img, laptop=0):
    model = YOLO("yolo26n.pt")

    # object classes
    classNames = ["laptop"
                  ]

    # success, img = cap.read()
    results = model(img, stream=True)
    list_of_center =[(0,0)]

    # coordinates
    for re in results:

        boxes = re.boxes

        for box in boxes:
            # bounding box
            cls = int(box.cls[0])
            if cls == 63 or cls == 72 or cls == 62:
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)  # convert to int values
                list_of_center.append((int((x1+x2)/2),int((y1+y2)/2)))
    min_dis = 10000
    min_center = (0,0)
    if len(list_of_center) == 0: 
        print("error at the search of the center")
        return 0 
    for center in list_of_center:
        distance_from_center = abs(center[0] - len(img[0]) / 2)
        if distance_from_center < min_dis:
            min_center = center
    return -(min_center[0] - len(img[0]) / 2)

num_of_laptop = 0

def turn_to_the_middle_of_laptop(laptop, list_of_laptop):
    global num_of_laptop
    ###### put the computer in the middle of the image#####
    if num_of_laptop == 0:
        turn_cw(laptop.theta)
    else:
        ###### the case that we continue to the next laptop #######
        turn_cw(90)
        # we do a trigo calculation to move to the next laptop
        theta_diff = laptop.theta - list_of_laptop[num_of_laptop - 1].theta
        move_front((laptop.r + list_of_laptop[num_of_laptop - 1].r) * np.cos(theta_diff / 2))
        if laptop.r < list_of_laptop[num_of_laptop - 1].r:
            turn_cw(- 90)
            in_front = False
        else:
            in_front = True
            turn_cw(90)

##############################################################################################
################################# navigate ###################################################
##############################################################################################
def navigate(laptop, list_of_laptop):
    global num_of_laptop
    in_front = True
    ###### put the computer in the middle of the image#####
    turn_to_the_middle_of_laptop(laptop, list_of_laptop)

    ###### move to laptop 60 cm ######
    r = radar.test_measure()
    if r == None:
        r = 0
    cap =  cv2.VideoCapture(2)
    cap.set(3, 1280)
    cap.set(4, 720)

    ###### the case that we continue to the next laptop and we need correction #######
    if num_of_laptop > 0:
        success, img = cap.read()
        if r == 0:
            print("error at the matal -check connection")
            move_front(-1)
        else:
            move_front(10)
            x, y = center_of_laptop(img, laptop)
            laptop.set_cordinates(x, y)
            THETA_BY_PIXEL = 1/3
            turn_cw(THETA_BY_PIXEL * laptop.how_much_angle_move())
            ###### update r ######
            r = radar.test_measure()
            if r == None:
                r = 0


    while r > 60 or r == 0:
        success, img = cap.read()
        if r == 0:
            print("error at the matal - check connection")
            r = radar.test_measure()
            continue
        else:
            move_front(10)
            dis_dif = center_of_laptop(img, laptop)
            #laptop.set_cordinates(x, y)
            THETA_BY_PIXEL = - 1/60
            print(THETA_BY_PIXEL * dis_dif)
            turn_cw(THETA_BY_PIXEL * dis_dif)
            r = radar.test_measure()
    num_of_laptop += 1
    # חסר פה התייחסות מה קורה אם המחשב מלפנים או מאחור מאחור זה פשוט יותר אני חושב שזה תפקיד של ההמשך
    ############### Circumvention #################

    if in_front:
        Circumvention()
    else:
        pass

    #now we are face to the back of laptop, we need to search the code:
    ############## search the password ############
    matal_stepper = move_matal.MatalStepper()
    directory_in_str = square_detection.FILE
    #we create a group of password photo
    square_detection.capture_image()
    matal_stepper.step(-2)



    if square_detection.check_notes(directory_in_str):
        password = square_detection.run_detection(directory_in_str)
        return password
    else:
        return 0

    
def the_function_that_we_dont_need():
    print("we are loser but not like tsevet phink")
    print("everybody hate tsevet phink")
    print("despite this fact, it's our responsability")






if __name__ == '__main__':

    ####################first section - scan ##########################

    list_of_laptop_real = scan()
    print("num of laptops are:", len(list_of_laptop_real))

    ####################navigate to each laptop######################
    for laptop in list_of_laptop_real:
        password = navigate(laptop, list_of_laptop_real) 
        if password != 0:
            break

    #################### move near to computer########################



    #################### enter the USB to laptop #####################

    usb_in = calibrate_usb()
    i = 0
    while not usb_in:
        i += 1
        move_front(-2)
        # call to function that Itai did. to precise the position
        usb_in = calibrate_usb()
        if i > 10:
            the_function_that_we_dont_need()
            break

    ###### now cyber (cyber) for the laptop and sending th file ########


