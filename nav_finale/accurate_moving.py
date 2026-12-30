from time import sleep

from gpiozero import Motor, PWMOutputDevice


CALIBRATION = {
    "forw": [(0, 0), (0.1, 0.5), (0.2, 2.1), (0.3, 4.65), (0.4, 9.35),
             (0.5, 13.2), (0.6, 16.4), (0.7, 21.1), (0.8, 24.55), (0.9, 29.55)],
    "back": [(0, 0), (0.1, 0.4), (0.2, 1.3), (0.3, 2.75), (0.4, 4.85),
             (0.5, 7.2), (0.6, 9.15), (0.7, 11.95), (0.8, 14.05), (0.9, 16.55)],
    "right": [(0, 0), (0.1, 4.5), (0.2, 16), (0.3, 27.5), (0.4, 47),
              (0.5, 69), (0.6, 86), (0.66, 90)],
    "left": [(0, 0), (0.1, 4), (0.2, 14), (0.3, 25), (0.4, 45),
             (0.5, 58), (0.6, 72), (0.75, 90)],
}

STEADY_SPEED = {"forw": 40.4, "back": 23.1, "right": 195.0, "left": 195.0}


def time_for(direction, amount):
    """Motor run time [s] needed to move `amount` (cm, or degrees for turns)."""
    if amount < 0:
        raise ValueError("amount must not be negative")

    points = CALIBRATION[direction]
    for (t0, d0), (t1, d1) in zip(points, points[1:]):
        if amount <= d1:
            return t0 + (amount - d0) * (t1 - t0) / (d1 - d0)

    last_time, last_amount = points[-1]
    return last_time + (amount - last_amount) / STEADY_SPEED[direction]


class Vehicle:

    def __init__(self):
        self.left_motor = Motor(forward=26, backward=20)
        self.left_pwm = PWMOutputDevice(16)
        self.left_pwm.value = 0

        self.right_motor = Motor(forward=14, backward=15)
        self.right_pwm = PWMOutputDevice(17)
        self.right_pwm.value = 0

    def forward(self):
        self.left_pwm.value = 1
        self.left_motor.forward(speed=0.7)
        self.right_pwm.value = 1
        self.right_motor.forward(speed=0.7)

    def backward(self):
        self.right_pwm.value = 0.2
        self.right_motor.backward(speed=1)

        self.left_pwm.value = 0.2
        self.left_motor.backward(speed=.6)

    def turn_right(self):
        self.left_motor.forward(speed=1)
        self.left_pwm.value = 1
        self.right_motor.backward(speed=1)
        self.right_pwm.value = 1

    def turn_left(self):
		
        self.right_motor.forward(speed=1)
        self.right_pwm.value = 1
        self.left_motor.backward(speed=1)
        self.left_pwm.value = 1

    def stop(self):
        self.left_motor.stop()
        self.right_motor.stop()


    def forward_distance(self, cm):
        self._run_for("forw", time_for("forw", cm))

    def backward_distance(self, cm):
        self._run_for("back", time_for("back", cm))

    def turn_right_angle(self, degrees):
        self._run_for("right", time_for("right", degrees))

    def turn_left_angle(self, degrees):
        self._run_for("left", time_for("left", degrees))

    def _run_for(self, direction, seconds):
        command = self.map_key_to_command(direction)
        try:
            command()
            sleep(seconds)
        finally:
            self.stop()  # also stops the motors on Ctrl+C


    def map_key_to_command(self, key):
        mapa = {
            "forw": self.forward,
            "back": self.backward,
            "right": self.turn_right,
            "left": self.turn_left,
        }
        return mapa[key]

    def moving(self):
        """Move for a given time."""
        key = input("enter direction, time: (ex. forw 2): ")
        direction, seconds = key.split()
        print(f"moving in direction {direction} for {seconds} seconds")
        self._run_for(direction, float(seconds))

    def moving_distance(self):
        """Move a given distance (forw/back, cm) or angle (right/left, degrees)."""
        key = input("enter direction, cm or degrees: (ex. forw 20, right 90): ")
        direction, amount = key.split()
        seconds = time_for(direction, float(amount))
        unit = "cm" if direction in ("forw", "back") else "degrees"
        print(f"moving {direction} {amount} {unit} ({seconds:.2f} seconds)")
        self._run_for(direction, seconds)

    def move_forward(self, d):
        if d>0:
            self.forward_distance(abs(d))
        if d<0:
            self.backward_distance(abs(d))
        return 1


    def turn(self, theta):
        while theta>180:
            theta=theta-360
        while theta<-180:
            theta=theta+360
   
        if theta>0:
            self.turn_right_angle(abs(theta))
        if theta<0:
            self.turn_left_angle(abs(theta))

if __name__ == "__main__":
    rpi_vehicle = Vehicle()
    while True:
        rpi_vehicle.moving_distance()
