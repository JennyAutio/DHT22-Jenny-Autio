import dht
import machine
import network
import time

from umqtt.simple import MQTTClient

# Yhdistetään Iphonen tukiasemaan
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

# Aloitetaan MQTT viestin lähettäminen. Tarkoituksena lähettää FoCarin anturista
# lämpötila- ja kosteusarvoja.
client=MQTTClient(b"picow","iot.research.hamk.fi",keepalive=60)
client.connect()

sensor = dht.DHT22(machine.Pin(16))
# pidetään led päällä, että nähdään toimiiko
led = machine.Pin("LED", machine.Pin.OUT)

# Ensimmäinen mittaus
sensor.measure()
temperature = sensor.temperature()
humidity = sensor.humidity()

# Lähetetään ensimmäiset arvot heti
client.publish(b"HAMK/Fo/DHT22/1022073/lampotila", str(temperature))
client.publish(b"HAMK/Fo/DHT22/1022073/kosteus", str(humidity))

# Mitataan aina uudestaan 10 sekunin välein
while True:
    time.sleep(10)
    # Uusi mittaus
    sensor.measure()
    temperatureA = sensor.temperature()
    humidityB = sensor.humidity()

    # Verrataan vanhoihin arvoihin ja lähetetään viesti, jos arvot poikkeavat
    if temperature != temperatureA or humidity != humidityB:

        client.publish(b"HAMK/Fo/DHT22/1022073/lampotila", str(temperatureA))
        client.publish(b"HAMK/Fo/DHT22/1022073/kosteus", str(humidityB))

        # Päivitetään vanhat arvot silmukan lopussa
        temperature = temperatureA
        humidity = humidityB

        print("MQTT-viesti lähetetty")

    else:
        print("Ei muutoksia, viestiä ei lähetetä.")



   
