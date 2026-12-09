import time
from machine import Pin

# Replace 25 with the correct GPIO number for your board's built-in LED
led1 = Pin(47, Pin.OUT)
led2 = Pin(6, Pin.OUT)

while True:
    led1.toggle()
    led2.toggle()      # Toggles the LED state (on/off)
    time.sleep(0.5)   # Wait for 0.5 seconds