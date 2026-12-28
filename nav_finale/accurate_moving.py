
from gpiozero import Motor, PWMOutputDevice
from time import sleep

class Vehicle:
	
	#right backwards = 20, right forward = 26, right PWM = 21.
	#left backwards = 27, left forward = 18, left PWM = 17.
	
	
	def __init__(self):	
		self.left_motor = Motor(forward = 26, backward = 20)
		self.left_pwm = PWMOutputDevice(16)
		self.left_pwm.value = 0
		
		self.right_motor = Motor(forward = 14, backward = 15)
		self.right_pwm = PWMOutputDevice(17)
		self.right_pwm.value = 0



	def forward(self):
		self.left_pwm.value = 1
		self.left_motor.forward(speed = 0.7)

		self.right_pwm.value = 1
		self.right_motor.forward(speed = 0.7)
		
	def backward(self):
		self.right_pwm.value = 0.2
		self.right_motor.backward(speed = 0.7)
		self.left_pwm.value = 0.2
		self.left_motor.backward(speed = 0.7)
		

	def turn_right(self):
		self.left_motor.forward(speed = 1)
		self.left_pwm.value = 1
		
		self.right_motor.backward(speed = 1)
		self.right_pwm.value = 1
		
			
	def turn_left(self):
		self.left_motor.backward(speed = 1)
		self.left_pwm.value = 1
		                                                                                       
		self.right_motor.forward(speed = 1)
		self.right_pwm.value = 1
		
		
	def map_key_to_command(self,key):
		mapa = {
			"forw" : self.forward,
			"back" : self.backward,
			"right" : self.turn_right,
			"left" : self.turn_left,
		}
		return mapa[key]
		
	def moving(self):
		key = input("enter direction, time: (ex. forw 2): ")
		direction,time = key.split()
		command = self.map_key_to_command(direction)
		command()
		print(f"moving in direction {direction} for {time} seconds: ")
		sleep(float(time))
		rpi_vehicle.left_motor.stop()
		rpi_vehicle.right_motor.stop()
		return
		
#def main(vehicle):
#	while True:
#		vehicle.moving()		
#
#rpi_vehicle = Vehicle()
#main(rpi_vehicle)
		
		
def move(x): #gets distance
	speed=20 #in cm/s
	if x>0:
		self.forward()
	else:
		self.backward()
	time_to_move=float(x/speed)
	sleep(time_to_move)
	rpi_vehicle.left_motor.stop()
	rpi_vehicle.right_motor.stop()
	return
		
		
def turn(theta):
	speed =80 # in deg/s
	if theta>0:
		self.turn_right()
	else:
		self.turn_left()
	time_to_turn=float(theta/speed)
	sleep(time_to_turn)
	rpi_vehicle.left_motor.stop()
	rpi_vehicle.right_motor.stop()
	return
		
		
		
		
		
		
		
		
