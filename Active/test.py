import time
from machine import Pin

quad = Pin(47, Pin.OUT)
skyline = Pin(38, Pin.OUT)
buck = Pin(21, Pin.OUT)
timberline = Pin(18, Pin.OUT)
kp = Pin(17, Pin.OUT)
whiff = Pin(10, Pin.OUT)
snubber = Pin(9, Pin.OUT)
drEast = Pin(8, Pin.OUT)
tbar = Pin(7, Pin.OUT)

quadDict = {"name": "SuperQuad", "status" : "", "led" : quad}
timberDict = {"name": "Timberline", "status" : "", "led" : timberline}
skyDict = {"name": "Skyline", "status" : "", "led" : skyline}
whiffDict = {"name": "Whiffletree SuperQuad", "status" : "", "led" : whiff}
buckDict = {"name": "Bucksaw Express", "status" : "", "led" : buck}
tbarDict = {"name": "#3 T-Bar/Bateau", "status" : "", "led" : tbar}
kpDict = {"name": "King Pine", "status" : "", "led" : kp}
snubDict = {"name": "Snubber", "status" : "", "led" : snubber}
drEastDict = {"name": "Double Runner East", "status" : "", "led" : drEast}

# Sorted top to bottom, for testLeds
liftList = [quadDict,skyDict,buckDict,timberDict,kpDict,whiffDict,snubDict,drEastDict,tbarDict]

for item in liftList:
  item['led'].on()
  time.sleep(.5)
  item['led'].off()