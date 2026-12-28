import cv2
import math
import copy
import numpy as np
import pipeline

def mask_black(image):
    image1 = np.copy(image)
# Source - https://stackoverflow.com/a/75046306
# Posted by Mark Setchell
# Retrieved 2026-11-26, License - CC BY-SA 4.0


    # Convert Image to Image HSV
    hsv = cv2.cvtColor(image1, cv2.COLOR_BGR2HSV)

    # Defining lower and upper bound HSV values
    lower = np.array([0, 0, 0])
    upper = np.array([360,255,90])



    # Defining mask for detecting color
    mask = cv2.inRange(hsv, lower, upper)
    # Display Image and Mask


    return mask

def detect_usb_entier(image):
    image = image[100:330 ,: ]
    gradient_magnitude = mask_black(image)

    contours, _ = cv2.findContours(gradient_magnitude, cv2.RETR_TREE,
                                   cv2.CHAIN_APPROX_SIMPLE)
    x_min = 0
    y_min = 500
    

    for cnt in contours:
        area = cv2.contourArea(cnt)
        valid = False
        

        # Shortlisting the regions based on there area.
        if area > 1000:
            approx = cv2.approxPolyDP(cnt,
                                      0.009 * cv2.arcLength(cnt, True), True)
            print(approx)
            for point in approx:
                if point[0][1] < 120:
                    valid = True
            for point in approx:
                if point[0][0] > x_min and valid:
                    x_min = point[0][0]
                    y_min = point[0][1]
            



            # Checking if the no. of sides of the selected region is 7.
           
            if (len(approx) >= 3) and (len(approx) <= 13) and valid:
                cv2.drawContours(image, [approx], 0, (0, 0, 255), 10)
                cv2.circle(image, (x_min, y_min), radius=3, color=(0, 255, 0), thickness=4)

    # Display result
    return x_min, y_min

def detect_high_of_type_c_entier(image):
    image = image[100:320 ,: ]
    gradient_magnitude = mask_black(image)

    contours, _ = cv2.findContours(gradient_magnitude, cv2.RETR_TREE,
                                   cv2.CHAIN_APPROX_SIMPLE)
    x_min_y = 0
    y_min = 400
    x_max_y = 0
    y_max = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)
        valid = False
        

        # Shortlisting the regions based on there area.
        if area > 1000:
            approx = cv2.approxPolyDP(cnt,
                                      0.009 * cv2.arcLength(cnt, True), True)
            for point in approx:
                if point[0][1] < 120:
                    valid = True
            for point in approx:
				
                if point[0][1] <= y_min and valid:
                    x_min_y = point[0][0]
                    y_min = point[0][1]



			
            # Checking if the no. of sides of the selected region is 7.
            for point in approx:
				
                if point[0][1] >= y_max and valid:
                    x_max_y = point[0][0]
                    y_max = point[0][1]	
                   
            
            if (len(approx) >= 3) and (len(approx) <= 13) and valid:
                cv2.drawContours(image, [approx], 0, (0, 0, 255), 10)
                cv2.circle(image, (x_min_y, y_min), radius=3, color=(0, 255, 0), thickness=4)
                cv2.circle(image, (x_max_y, y_max), radius=3, color=(0, 255, 0), thickness=4)

    # Display result
    return y_max - y_min
   
   
def distance_between_points_x(point1, point2):
    return point1[0] - point2[0]


def distance_between_image(image1, image2):
    point1 = detect_usb_entier(image1)
    point2 = detect_usb_entier(image2)
    return distance_between_points_x(point1, point2)


# Acynchronous mode example
import asyncio
import sys
from async_stepper import AsyncStepper

# Motor side: 
# - Positive - we distance the module and the engine
# - Negative - we get closer

# Motor Right (Looking at the direction of the usb): 
# - Positive - CCW
# - Negative - CC

# Motor Left (Looking at the direction of the usb): 
# - Positive - CC
# - Negative - CCW

async def main_new(a):
    
    motorS = AsyncStepper(2048, 21, 26, 16, 20)
    motorS.set_speed(30)
    b=int(a*67.114)
    await motorS.step(b)

    motorS.stop()
    await asyncio.sleep(0.5)
    
def sideways(a):
    asyncio.run(main_new(a))
    
    
    
   
    
image0 = cv2.imread("image0.png")

import cv2
import time

cap = cv2.VideoCapture(0)
time.sleep(1)
ret,frame = cap.read()
	#if cv2.waitKey(1) & 0xFF == ord('y'):
#cv2.imshow('img1', frame)
cv2.imwrite('image1.png', frame)
cv2.destroyAllWindows()
		
cap.release()

image1 = cv2.imread("image1.png", cv2.IMREAD_COLOR|cv2.IMREAD_IGNORE_ORIENTATION)


pixel = 616-157
mm = 6.5
change_rate = mm/ pixel

def distance_to_move_mm(image1, image2):
    if detect_usb_entier(image2)[0] > 630:
	    return 4
	    
    var = distance_between_image(image1, image2)
    print(f'Distance raw: {var}')
    return - change_rate * var


x = detect_usb_entier(image1)
print(x[0], x[1])
print(detect_high_of_type_c_entier(image1))
vc = cv2.VideoCapture(0)
while True:
    cv2.imshow("po", image1)
    key = cv2.waitKey(20)
    if key == 27: # exit on ESC
        break

"""
var = distance_to_move_mm(image0, image1)
print(var)
while(abs(var)>=1):
	print(f'Distance mm: {var}')
	sideways(var)
	cap = cv2.VideoCapture(0)
	time.sleep(1)
	ret,frame = cap.read()
	cv2.imwrite('image1.png', frame)
	cv2.destroyAllWindows()
	cap.release()
	image1 = cv2.imread("image1.png", cv2.IMREAD_COLOR|cv2.IMREAD_IGNORE_ORIENTATION)
	var=distance_to_move_mm(image0, image1)
	sideways(var)
"""
pipeline.function_that_do_anything()


