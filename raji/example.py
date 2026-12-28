
import curses
from gpiozero import Motor, PWMOutputDevice

class Vehicle:
	
	#right backwards = 20, right forward = 26, right PWM = 21.
	#left backwards = 27, left forward = 18, left PWM = 17.
	
	
	def __init__(self):
		self.left_motor = Motor(forward = 26, backward = 20)
		self.left_pwm = PWMOutputDevice(21)
		self.left_pwm.value = 0
		
		self.right_motor = Motor(forward = 18, backward = 27)
		self.right_pwm = PWMOutputDevice(17)
		self.right_pwm.value = 0
		
	
	def forward(self):
		self.left_motor.forward()
		self.left_pwm.value = 0.2
		
		self.right_motor.forward()
		self.right_pwm.value = 0.2
		
	def backward(self):
		self.left_motor.backward()
		self.left_pwm.value = 0.2
		
		self.right_motor.backward()
		self.right_pwm.value = 0.2
		
		
	def turn_right(self):
		self.left_motor.forward()
		self.left_pwm.value = 1
		
		self.right_motor.backward()
		self.right_pwm.value = 1
		
			
	def turn_left(self):
		self.left_motor.backward()
		self.left_pwm.value = 1
		                                                                                       
		self.right_motor.forward()
		self.right_pwm.value = 1
		
	def map_key_to_command(self,key):
		mapa = {
			curses.KEY_UP : self.forward,
			curses.KEY_DOWN : self.backward,
			curses.KEY_RIGHT : self.turn_right,
			curses.KEY_LEFT : self.turn_left,
		}
		return mapa[key]
		
	def control(self, key):
		return self.map_key_to_command(key)
		
rpi_vehicle = Vehicle()

def main(window):
	next_key = None
	while True:
		if next_key is None:
			key = window.getch()
			print(key)
		else:
			key = next_key
			next_key = None
		
		if key != -1:
			curses.halfdelay(1)
			
			action = rpi_vehicle.control(key)
			if action:
				action()
			next_key = key
			while next_key == key:
				next_key = window.getch()
			rpi_vehicle.left_motor.stop()
			rpi_vehicle.right_motor.stop()
		
		else:
			rpi_vehicle.left_motor.stop()
			rpi_vehicle.right_motor.stop()
			
curses.wrapper(main)


print("stopped")                            	
		
print("hello")
 
