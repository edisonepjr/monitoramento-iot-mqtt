"""
publisher.py
Simulador de sensor de temperatura via MQTT
Publica dados de temperatura a cada 5 segundos
"""

import paho.mqtt.client as mqtt
import json
import time
import random
from datetime import datetime

# ── Configurações ──────────────────────────────────────────
BROKER   = "broker.hivemq.com"   # broker público (sem auth)
PORT     = 1883
TOPIC    = "iot/sensor/temperatura"
CLIENT_ID = "sensor_pub_01"

# ── Callbacks ─────────────────────────────────────────────
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"[PUBLISHER] ✅ Conectado ao broker {BROKER}")
    else:
        print(f"[PUBLISHER] ❌ Erro de conexão, código: {rc}")

def on_publish(client, userdata, mid):
    print(f"[PUBLISHER] 📤 Mensagem {mid} entregue ao broker")

# ── Inicialização do cliente ───────────────────────────────
client = mqtt.Client(client_id=CLIENT_ID)
client.on_connect = on_connect
client.on_publish  = on_publish

print(f"[PUBLISHER] Conectando ao broker {BROKER}:{PORT} ...")
client.connect(BROKER, PORT, keepalive=60)
client.loop_start()

# ── Loop principal ─────────────────────────────────────────
print("[PUBLISHER] Iniciando envio de dados a cada 5 segundos. Ctrl+C para parar.\n")
try:
    while True:
        payload = {
            "sensor_id":   CLIENT_ID,
            "temperatura": round(random.uniform(20.0, 35.0), 2),
            "unidade":     "°C",
            "timestamp":   datetime.now().isoformat()
        }
        msg = json.dumps(payload)
        result = client.publish(TOPIC, msg, qos=1)
        print(f"[PUBLISHER] 🌡  Publicado → {msg}")
        time.sleep(5)

except KeyboardInterrupt:
    print("\n[PUBLISHER] Encerrando...")
finally:
    client.loop_stop()
    client.disconnect()
    print("[PUBLISHER] Desconectado.")
