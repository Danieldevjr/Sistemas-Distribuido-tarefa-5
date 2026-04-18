import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    topico = msg.topic
    
    # Converte a mensagem recebida para float
    valor = float(msg.payload.decode())
    
    # --- ATUADOR 1: IRRIGADOR (Responde à Umidade) ---
    if "umidade" in topico:
        if valor < 40.0:
            print(f"💧 ALERTA! Umidade baixa ({valor}%). LIGANDO O IRRIGADOR!")
        else:
            print(f"✅ Umidade OK ({valor}%). Irrigador desligado.")
            
    # --- ATUADOR 2: VENTILAÇÃO (Responde à Temperatura) ---
    elif "temperatura" in topico:
        if valor > 35.0:
            print(f"🔥 ALERTA! Temperatura alta ({valor}°C). LIGANDO VENTILAÇÃO!")
        else:
            print(f"✅ Temperatura OK ({valor}°C). Ventilação desligada.")

# Criamos o cliente MQTT
client = mqtt.Client()
client.on_message = on_message

# Conectamos ao Broker público na porta correta
client.connect("test.mosquitto.org", 1883, 60)

# Usamos o '#' para o atuador escutar tanto a umidade quanto a temperatura
client.subscribe("fazenda/sensor/#")

print("Sistemas atuadores (Irrigação e Ventilação) aguardando comandos...")

# Mantém o script rodando
client.loop_forever()