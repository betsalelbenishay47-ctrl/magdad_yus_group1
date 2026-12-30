import sys
from time import sleep
from gpiostepper import Stepper


# 1010
# 0110
# 0101
# 1001

class USBStepper:
	def __init__(self, speed = 100, number_of_steps = 32, number_of_steps_per_rot = 400, step_seq = [[1,0,1,0],[0,1,1,0],[0,1,0,1],[1,0,0,1]], pins=[18,23,25,24]):
		self.step_motor1 = Stepper(motor_pins=pins, number_of_steps = number_of_steps, step_sequence=step_seq)
		self.step_motor1.set_speed(speed)
		self.theta = 0
		
	def move_angle(self, angle):
		n_steps = angle // 0.9
		self.step_motor1.step(n_steps)
		self.theta += n_steps * 0.9
	
	def step(self, steps):
		self.step_motor1.step(steps)
		self.theta += steps * 0.9
		
	def get_motor_delay(self):
		return self.step_motor1.step_delay

	def get_theta(self):
		return self.theta
	
	def insert(self):
		self.step(150)
		return
	
	def remove(self):
		self.step(-150)
		return

if __name__ == '__main__':
	matal = USBStepper()
	matal.step(float(sys.argv[1]))
