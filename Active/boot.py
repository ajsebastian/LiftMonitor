# This file is executed on every boot (including wake-boot from deepsleep)
#import esp
#esp.osdebug(None)
#import webrepl
#webrepl.start()
import senko
import wifimgr


wlan = wifimgr.get_connection()
if wlan is None:
    print("Could not initialize the network connection.")
    while True:
        pass  # you shall not pass :D
else:
  print("ESP online")

OTA = senko.Senko(user="ajsebastian", repo="LiftMonitor", files=["main.py,boot.py,wifimgr.py,wifiConnect.py"])

    if OTA.update():
        print("Updated to the latest version! Rebooting...")
        machine.reset()
    else:
        print("Files are up to date!")