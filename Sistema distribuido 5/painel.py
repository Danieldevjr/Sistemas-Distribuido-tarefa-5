import tkinter as tk
import paho.mqtt.client as mqtt

# --- LÓGICA DO MQTT ---
def on_message(client, userdata, msg):
    topico = msg.topic
    valor = msg.payload.decode()
    
    # Se a mensagem for do sensor de UMIDADE
    if "umidade" in topico:
        texto_umidade.config(text=f"Umidade do Solo: {valor}%")
        if float(valor) < 40.0:
            texto_umidade.config(fg="red")
        else:
            texto_umidade.config(fg="green")
            
    # Se a mensagem for do sensor de TEMPERATURA
    elif "temperatura" in topico:
        texto_temperatura.config(text=f"Temperatura: {valor}°C")
        if float(valor) > 35.0:
            texto_temperatura.config(fg="orange") # Laranja se estiver muito quente
        else:
            texto_temperatura.config(fg="blue") # Azul se estiver amena

# Configurando o Cliente MQTT
client = mqtt.Client()
client.on_message = on_message
client.connect("test.mosquitto.org", 1883, 60)
client.subscribe("fazenda/sensor/#")
client.loop_start() 

# --- LÓGICA DA INTERFACE GRÁFICA (TKINTER) ---
janela = tk.Tk()
janela.title("Fazenda Inteligente - Painel de Controle")
janela.geometry("400x250") # Aumentei um pouco o tamanho da janela para caber tudo

titulo = tk.Label(janela, text="Monitoramento Agrícola", font=("Arial", 16, "bold"))
titulo.pack(pady=20)

# Label da Umidade
texto_umidade = tk.Label(janela, text="Umidade do Solo: Aguardando...", font=("Arial", 14))
texto_umidade.pack(pady=10)

# NOVO: Label da Temperatura
texto_temperatura = tk.Label(janela, text="Temperatura: Aguardando...", font=("Arial", 14))
texto_temperatura.pack(pady=10)

janela.mainloop()
client.loop_stop()