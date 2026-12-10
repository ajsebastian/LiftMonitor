import time
from machine import Pin
import urequests

url = 'https://www.boltonvalley.com/wp-admin/admin-ajax.php?action=get_prop_conditions'
resp = urequests.get(url, timeout=10)
if resp.status_code != 200:
    print("error fetching data")
print("data fetched")
data = resp.json()
liftList = data["report"]["facilities"]["lifts"]
for lift in liftList:
  if "Open" in lift["statuses"]:
    print("woo")
  else:
    print("boo")
  