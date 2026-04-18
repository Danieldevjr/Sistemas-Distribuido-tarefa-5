import paho.mqtt.client as mqtt
import time
import random

# Lógica linha a linha:
# 1. 'mqtt.Client()' cria a instância do cliente que vai se comunicar com o Broker.
client = mqtt.Client()

# 2. 'client.connect()' estabelece a conexão com o intermediário. Aqui usamos um servidor público gratuito para testes na porta padrão (1883).
client.connect("test.mosquitto.org", 1883, 60)

print("Sensor de Umidade ligado. Enviando dados...")

# 3. Iniciamos um loop infinito para manter o sensor "lendo" dados continuamente.
while True:
    # 4. 'random.uniform' gera um valor simulado de umidade entre 30% e 80%.
    umidade = round(random.uniform(30.0, 80.0), 2)
    
    # 5. 'client.publish()' é o coração da comunicação indireta[cite: 67]. 
    # Ele envia a mensagem (str(umidade)) para um "tópico" específico ("fazenda/sensor/umidade").
    client.publish("fazenda/sensor/umidade", str(umidade))
    
    print(f"Umidade publicada: {umidade}%")
    
    # 6. 'time.sleep(5)' pausa o script por 5 segundos antes de fazer a próxima leitura.
    time.sleep(5)