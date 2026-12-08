import wifimgr
import urequests
import time
import utime
from machine import Pin
import json

#ordered by current placement on sign. Will need to reorder them at some point 
#moved from right side of 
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

wlan = wifimgr.get_connection()
if wlan is None:
    print("Could not initialize the network connection.")
    while True:
        pass  # you shall not pass :D

print("ESP online")

url = 'https://apim-marketing-001.azure-api.net/FeedService/v1/Feed/Facilities/Areas/Lifts/All?resortName=sl&trailSortOrder=1&liftSortOrder=1&parkingSortOrder=0'
testLeds()

while True:

    update()
    time.sleep(300)
    testLeds()

#Moved below logic just for clarity
def update():
    resp = urequests.get(url)
    if resp.status_code != 200:
        print("error fetching data")
        return
    print("data fetched")
    data = resp.json()
    print(data)
    #storeList = []
    now = utime.localtime()
    print(now)
    for lift in liftList:
        for new in data:
            if new['name'].lower() == lift['name'].lower():
                if lift['status'].lower() != new['status'].lower():
                    lift['status'] = new['status'].lower()
                    print(now)
                    print(lift['name'] + ": Status > " + lift['status'])

    for lift in liftList:
        if lift['status'] == 'open':
            lift['led'].on()
        else:
            lift['led'].off()
  
def testLeds():
    for item in liftList:
        item['led'].on()
        time.sleep(.5)
        item['led'].off()