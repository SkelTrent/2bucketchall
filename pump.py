#3...7 9/16
import time
import math
import threading
from gpiozero import DigitalOutputDevice as gp
last_time = time.monotonic()
start=float(input("start pin in inches: "))
end=float(input("end pin in inches: "))
diameter=float(input("diameter of the bucket in inches: "))
time_to_fill=int(input("time to fill in seconds: "))
volume_of_required_water=math.pi*(diameter/2)**2*(end-start)*0.004329 #volume in gallons
print(volume_of_required_water)
def fail_safe_time():
    global last_time
    if time.monotonic() - last_time > 8:  # If more than 8 seconds have passed
        gp.on()
        time.sleep(0.5)  # Keep the pin on for 0.5 second
        gp.off()
        last_time = time.monotonic()
t = threading.Thread(target=fail_safe_time, daemon=True)
t.start() # This will start the fail-safe thread in the background

