"""
subscriber.py
Subscriber MQTT — recebe dados de temperatura e exibe no terminal
Também envia os dados para a API Flask via HTTP
"""

import paho.mqtt.client as mqtt
import json
import requests
from datetime import datetime

# ── Configurações ──────────────────────────────────────────
BROKER    = "broker.hivemq.com"
PORT      = 1883
TOPIC     = "iot/sensor/temperatura"
CLIENT_ID = "sensor_sub_01"
API_URL   = "http://127.0.0.1:5000/temperatura"   # endpoint Flask

# ── Callbacks ─────────────────────────────────────────────
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"[SUBSCRIBER] ✅ Conectado ao broker {BROKER}")
        client.subscribe(TOPIC, qos=1)
        print(f"[SUBSCRIBER] 📡 Inscrito no tópico: {TOPIC}\n")
    else:
        print(f"[SUBSCRIBER] ❌ Erro de conexão, código: {rc}")

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode("utf-8"))
        ts  = payload.get("timestamp", datetime.now().isoformat())
        sid = payload.get("sensor_id", "?")
        tmp = payload.get("temperatura", "?")
        uni = payload.get("unidade", "°C")

        print(f"[SUBSCRIBER] 📥 Recebido de [{sid}] — {tmp} {uni}  ({ts})")

        # Envia para a API Flask (ignora se API estiver offline)
        try:
            r = requests.post(API_URL, json=payload, timeout=2)
            if r.status_code == 201:
                print(f"[SUBSCRIBER]    ↳ Salvo na API ✔")
            else:
                print(f"[SUBSCRIBER]    ↳ API retornou {r.status_code}")
        except requests.exceptions.ConnectionError:
            print("[SUBSCRIBER]    ↳ API Flask offline (dado apenas exibido no terminal)")

    except json.JSONDecodeError:
        print(f"[SUBSCRIBER] ⚠️  Payload inválido: {msg.payload}")

# ── Inicialização do cliente ───────────────────────────────
client = mqtt.Client(client_id=CLIENT_ID)
client.on_connect = on_connect
client.on_message  = on_message

print(f"[SUBSCRIBER] Conectando ao broker {BROKER}:{PORT} ...")
client.connect(BROKER, PORT, keepalive=60)

print("[SUBSCRIBER] Aguardando mensagens... Ctrl+C para parar.\n")
try:
    client.loop_forever()
except KeyboardInterrupt:
    print("\n[SUBSCRIBER] Encerrando...")
    client.disconnect()
    print("[SUBSCRIBER] Desconectado.")
