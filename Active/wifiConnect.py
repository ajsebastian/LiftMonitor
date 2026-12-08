import network
import urequests

url = "https://meowfacts.herokuapp.com/"
WIFI_NETWORK='Sebastian'
WIFI_PASSWORD='Sugarloaf1'

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
if wlan.isconnected() == False:
  wlan.connect(WIFI_NETWORK, WIFI_PASSWORD)
while wlan.isconnected() == False:
  pass

print('connected!')
print("Connected to ",WIFI_NETWORK)

response = urequests.get(url)

print(response.text)