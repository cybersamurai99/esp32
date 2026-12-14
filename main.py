from machine import Pin
from neopixel import NeoPixel
import time

np = NeoPixel(Pin(7), 1)

np[0] = (25, 0, 0) # Red (or Green on v1.0.0)
np.write()
time.sleep(1)

np[0] = (0, 25, 0) # Green (or Red on v1.0.0)
np.write()
time.sleep(1)

np[0] = (0, 0, 25) # Blue
np.write()
time.sleep(1)

np[0] = (0, 0, 0)  # Off
np.write()

button = Pin(9, Pin.IN, Pin.PULL_UP)


def update_pixel(pin):
    np[0] = (0, 0, 25) if pin.value() == 0 else (0, 0, 0)
    np.write()


button.irq(
    handler=update_pixel,
    trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING,
)
update_pixel(button)