"""
import dht
import machine
"""
import network
import time


SSID = "iPhone (Jenny)"
PASSWORD = "11221122"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

print("Yhdistetään verkkoon...")

while not wlan.isconnected():
    time.sleep(1)

ip = wlan.ifconfig()[0]
print("IP osoite:",ip)





"""
sensor = dht.DHT22(machine.Pin(17))
led = machine.Pin("LED", machine.Pin.OUT)

while True:
    sensor.measure()
    temperature = sensor.temperature()
    if temperature > 25:
        led.on()
    else:
        led.off()
    print(temperature)
    time.sleep(2)

"""


   
