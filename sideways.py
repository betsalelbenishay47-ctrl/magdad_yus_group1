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
    
    motorS = AsyncStepper(2048, 19, 12, 22, 27)
    motorS.set_speed(30)
    b=int(a*67.114)
    await motorS.step(b)

    motorS.stop()
    await asyncio.sleep(0.5)
#asyncio.run(sys.argv[1])
if __name__ == '__main__':
	asyncio.run(main_new(float(sys.argv[1])))
	
