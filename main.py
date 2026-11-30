"""
import dht
import machine
"""
import network
import time

from umqtt.simple import MQTTClient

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


client=MQTTClient(b"picow","iot.research.hamk.fi",keepalive=60)
client.connect()

client.publish(b"HAMK/Fo/testi",b"Hei MQTT")
client.disconnect()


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


   
