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
    url = 'https://www.boltonvalley.com/wp-admin/admin-ajax.php?action=get_prop_conditions'
    updateUrl = "https://discord.com/api/webhooks/1579988711746052167/Pq1KoynlxjKVk3qaUuifgK-RTVaSnxSsHRZko7SL3V3S5f3kxosmFaoiM1xGdE1sacPn"
    resp = urequests.get(url, timeout=10)
    if resp.status_code != 200:
        print("error fetching data")
        return
    print("data fetched")
    data = resp.json()
    data = data["report"]["facilities"]["lifts"]
    #print(data)
    #storeList = []
    for lift in liftList:
        for liftData in data:
            if liftData['name'].lower() == lift['name'].lower():
                if lift['status'] not in liftData['statuses']:
                    lift['status'] = liftData['statuses'][0].lower()
                    updateStr = lift['name'] + ": Status > " + lift['status']
                    print(updateStr)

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
    data = {"content": "Device " + devId + " had the following error: " + exception}
    response = requests.post(errorUrl, json=data)
    print(response.status_code)
    print(response.content)

#ordered by current placement on sign. Will need to reorder them at some point 
#moved from right side of 
wilderness = Pin(18, Pin.OUT)
vista = Pin(17, Pin.OUT)
midM = Pin(10, Pin.OUT)
snowflake = Pin(9, Pin.OUT)
timberline = Pin(8, Pin.OUT)
mightyMite = Pin(7, Pin.OUT)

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


wildDict = {"name": "Wilderness", "status" : "", "led" : wilderness}
vistaDict = {"name": "Vista", "status" : "", "led" : vista}
midMDict = {"name": "Mid Mountain", "status" : "", "led" : midM}
snowDict = {"name": "Snowflake", "status" : "", "led" : snowflake}
timbDict = {"name": "Timberline", "status" : "", "led" : timberline}
mightyMDict = {"name": "Mighty Mite", "status" : "", "led" : mightyMite}

# Sorted top to bottom, for testLeds
liftList = [wildDict,vistaDict,midMDict,snowDict,timbDict,mightyMDict]

### BEGIN LOOP LOGIC
testLeds()
wlan = wifimgr.get_connection()
#Should pass since we've cleared Boot
if wlan is None:
    print("Could not initialize the network connection.")
    while True:
        pass # waiting for wifimngr



while True:
    try:
        ntptime.settime()
        # Example: EST is UTC-5 (-5 * 3600 = -18000)
        UTC_OFFSET = -5 * 3600 
        local_time = time.localtime(time.time() + UTC_OFFSET)
        # local_time returns: (year, month, mday, hour, minute, second, weekday, yearday)
        year, month, day, hour, minute, second, _, _ = local_time
        print(f"{year}-{month:02d}-{day:02d} {hour:02d}:{minute:02d}:{second:02d}")
        #print(hour)
        if (hour < 8 or hour >=17):
            print("Sleeping due to off hours")
        else:
            update()
        time.sleep(300)
    except Exception as e:
        print("Fatal error:", e)
        reportError(e)
        time.sleep(5)
        machine.reset()
    
    #testLeds()