from gpiozero import OutputDevice
from time import sleep

PINS = [13,6,5,4]
outs = [OutputDevice(p) for p in PINS]

for name, i in [('coil 1 (GPIO 18)', 0), ('coil 2 (GPIO 25)', 2)]:
    input(f'Press Enter to power {name}')
    outs[i].on()
    sleep(5)
    outs[i].off()
