from insert_usb_new import USBStepper
from sideways_new import SIDEStepper

INSERT_STEPS = 100 # needs adjustment
MM_TO_STEPS = ??? # needs measurement by KLEIN

#still needs measurement after the change to the length of the rail
Rail_stepper = USBStepper()
Sideways_stepper = SIDEStepper()

def insert():
	Rail_stepper.step(INSERT_STEPS)
	

def remove():
	Rail_stepper.step(-INSERT_STEPS)
	
def adjust_mm(mm):
	Sideways_stepper.step(mm * MM_TO_STEPS)
	
