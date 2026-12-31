from scanscan import *
import square_detection
from stepper_call import *
import driving
from square_detection import *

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
    L1 = measure_adaptive()
    # rotate angle THETA with the matal
    matal_stepper.step(NUM_OF_STEPS) #each step is 0.8 -> 7.2 degrees
    # measuring L2
    L2 = measure_adaptive()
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




def move_front(x):
    car.move_forward(x)
    #car_x_val += x * np.cos(car_angle)
    #car_y_val += x * np.sin(car_angle)
    return 0

def turn_cw(theta):
    car.turn(theta)
    #car_angle += theta  strange behavior when uncommented

    return 0


def center_of_laptop(img, laptop=0):
    model = YOLO("yolo26n.pt")

    # object classes
    classNames = ["laptop"
                  ]

    # success, img = cap.read()
    results = model(img, stream=True)
    list_of_center = [(0, 0)]

    # coordinates
    for re in results:

        boxes = re.boxes

        for box in boxes:
            # bounding box
            cls = int(box.cls[0])
            if cls == 63 or cls == 72 or cls == 62:
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)  # convert to int values
                list_of_center.append((int((x1 + x2) / 2), int((y1 + y2) / 2)))
    min_dis = 10000
    min_center = (0, 0)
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

def move_to_the_laptop(laptop, list_of_laptop):
    r = measure_adaptive()
    if r == None:
        r = 0
    cap = cv2.VideoCapture(2)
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
            THETA_BY_PIXEL = 1 / 3
            turn_cw(THETA_BY_PIXEL * laptop.how_much_angle_move())
            ###### update r ######
            r = measure_adaptive()
            if r == None:
                r = 0

    while r > 60 or r == 0:
        success, img = cap.read()
        if r == 0:
            print("error at the matal - check connection")
            r = measure_adaptive()
            continue
        else:
            move_front(10)
            dis_dif = center_of_laptop(img, laptop)
            # laptop.set_cordinates(x, y)
            THETA_BY_PIXEL = - 1 / 60
            print(THETA_BY_PIXEL * dis_dif)
            turn_cw(THETA_BY_PIXEL * dis_dif)
            r = measure_adaptive()
        print("dis:", r)

##############################################################################################
################################# navigate ###################################################
##############################################################################################
def navigate(laptop, list_of_laptop):
    global num_of_laptop
    in_front = True
    ###### put the computer in the middle of the image#####
    turn_to_the_middle_of_laptop(laptop, list_of_laptop)

    ###### move to laptop 60 cm ######
    move_to_the_laptop(laptop, list_of_laptop)

    num_of_laptop += 1
    # חסר פה התייחסות מה קורה אם המחשב מלפנים או מאחור מאחור זה פשוט יותר אני חושב שזה תפקיד של ההמשך
    ############### Circumvention #################

    if in_front:
        Circumvention()
    else:
        pass

    # now we are face to the back of laptop, we need to search the code:
    ############## search the password ############
    directory_in_str = square_detection.FILE
    # we create a group of password photo
    square_detection.capture_image()
    matal_stepper.step(-2)

    if square_detection.check_notes(directory_in_str):
        password = square_detection.run_detection(directory_in_str)
        return password
    else:
        return 0



