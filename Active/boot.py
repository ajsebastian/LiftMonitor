# This file is executed on every boot (including wake-boot from deepsleep)
#import esp
#esp.osdebug(None)
#import webrepl
#webrepl.start()
import senko
import wifimgr
import machine
dev = False
wlan = wifimgr.get_connection()
if wlan is None:
    print("Could not initialize the network connection.")
    while True:
        pass  # you shall not pass :D
else:
  print("ESP online")
GITHUB_URL = "https://raw.githubusercontent.com/ajsebastian/LiftMonitor/main/Active"
OTA = senko.Senko(None, None, url=GITHUB_URL, files=["boot.py", "main.py"])
if dev == False:
  if OTA.fetch():
    print("Newer file versions found! Updating and Rebooting...")
    OTA.update()
    machine.reset()
  else:
    print("Files are up to date!")
else:
    print("Dev mode enabled")