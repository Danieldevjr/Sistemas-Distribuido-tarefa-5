import paho.mqtt.client as mqtt
import time
import random

client = mqtt.Client()

client.connect("test.mosquitto.org", 1883, 60)

print("Sensor de temperatura ligado. enviando os dados...")

while True:
    Temperatura = round(random.uniform(26.00, 40.0 ), 2)


    client.publish("fazenda/sensor/temperatura", str(Temperatura))

    print(f"Temperatura publicada: {Temperatura}°C")


    time.sleep(5)
