import wifimgr
import urequests
import time
import utime
import ntptime
from machine import Pin, PWM
import json
import senko
import binascii


### Functions
def update():

    updateUrl = "https://discord.com/api/webhooks/1579988711746052167/Pq1KoynlxjKVk3qaUuifgK-RTVaSnxSsHRZko7SL3V3S5f3kxosmFaoiM1xGdE1sacPn"
    try:
        resp = urequests.get(url,timeout=10)
    except e:
        reportError(e)
    if resp.status_code != 200:
        print("error fetching data")
        return
    print("data fetched")
    data = resp.json()
    #print(data)
    #storeList = []
    for lift in liftList:
        for new in data:
            if new['name'].lower() == lift['name'].lower():
                if lift['status'].lower() != new['status'].lower():
                    lift['status'] = new['status'].lower()
                    updateStr = lift['name'] + ": Status > " + lift['status']
                    print(updateStr)
                    #sending to discord server for logging
                    updateData = {"content": updateStr}
                    if (dev):
                      try:
                          response = urequests.post(updateUrl, json=updateData)
                          print(response.status_code)
                          print(response.content)
                      except OSError as e:
                          print(f"Discord reporting attempt failed: {e}")
                          reportError(e)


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

def reportError(exception):
    rawId = machine.unique_id()
    devId = binascii.hexlify(rawId).decode('utf-8')
    errorUrl =  "https://discord.com/api/webhooks/1579926502164795513/avvuqJTYEmyWKRDJ1Q64lYvJgbba_QM_jj0b0xfwGFIyWtlXYwDn4dtgfolTL4GjEXi-"
    data = {"content": "Device " + devId + " had the following error: " + str(exception)}
    response = urequests.post(errorUrl, json=data)
    print(response.status_code)
    print(response.content)
    time.sleep(60)
    machine.reset()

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

# PWM
# frequency = 5000
# quadPWM = PWM(47)
# skylinePWMPWMPWM = PWM(38)
# buckPWMPWM = PWM(21)
# timberlinePWM = PWM(18)
# kpPWM = PWM(17)
# whiffPWM = PWM(10)
# snubberPWM = PWM(9)
# drEastPWM = PWM(8)
# tbarPWM = PWM(7)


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

### BEGIN BOOT LOGIC

testLeds()
wlan = wifimgr.get_connection()
ntptime.timeout = 10
#Should pass since we've cleared Boot
if wlan is None:
    print("Could not initialize the network connection.")
    while True:
        pass # waiting for wifimngr
#Set time once on boot, rarely fails, will reboot if fails
try:
    ntptime.settime()
    print("Time synced successfully")
except OSError as e:
    print(f"NTP attempt failed: {e}")
    reportError(e)
    # EST
UTC_OFFSET = -5 * 3600 
local_time = time.localtime(time.time() + UTC_OFFSET)
year, month, day, hour, minute, second, _, _ = local_time
print(f"Synced Time: {year}-{month:02d}-{day:02d} {hour:02d}:{minute:02d}:{second:02d}")


url = 'https://apim-marketing-001.azure-api.net/FeedService/v1/Feed/Facilities/Areas/Lifts/All?resortName=sl&trailSortOrder=1&liftSortOrder=1&parkingSortOrder=0'

#Making more granular error checking
while True:
    local_time = time.localtime(time.time() + UTC_OFFSET)
    year, month, day, hour, minute, second, _, _ = local_time
    print(f"Run Time: {year}-{month:02d}-{day:02d} {hour:02d}:{minute:02d}:{second:02d}")
    #print(hour)
    if (hour < 8 or hour >=17):
        print("Sleeping due to off hours")
    else:
        update()
    time.sleep(300)

    
    #testLeds()