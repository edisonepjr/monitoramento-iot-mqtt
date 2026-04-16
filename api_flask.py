"""
api_flask.py
API REST com Flask para armazenamento dos dados de temperatura
Endpoints:
  POST /temperatura       — salva nova leitura
  GET  /temperatura       — lista todas as leituras
  GET  /temperatura/<id>  — retorna uma leitura específica
  GET  /status            — health-check
"""

from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# "Banco de dados" em memória (lista)
leituras = []
contador = 0

# ── Helpers ───────────────────────────────────────────────
def nova_leitura(dados: dict) -> dict:
    global contador
    contador += 1
    return {
        "id":          contador,
        "sensor_id":   dados.get("sensor_id", "desconhecido"),
        "temperatura": dados.get("temperatura"),
        "unidade":     dados.get("unidade", "°C"),
        "timestamp":   dados.get("timestamp", datetime.now().isoformat()),
        "recebido_em": datetime.now().isoformat()
    }

# ── Rotas ─────────────────────────────────────────────────
@app.route("/status", methods=["GET"])
def status():
    return jsonify({"status": "online", "total_leituras": len(leituras)}), 200


@app.route("/temperatura", methods=["POST"])
def salvar_temperatura():
    dados = request.get_json()
    if dados is None or "temperatura" not in dados:
        return jsonify({"erro": "JSON inválido ou campo 'temperatura' ausente"}), 400

    leitura = nova_leitura(dados)
    leituras.append(leitura)
    print(f"[API] 💾 Salvo: {leitura}")
    return jsonify(leitura), 201


@app.route("/temperatura", methods=["GET"])
def listar_temperaturas():
    sensor = request.args.get("sensor_id")
    resultado = leituras
    if sensor:
        resultado = [l for l in leituras if l["sensor_id"] == sensor]
    return jsonify({"total": len(resultado), "leituras": resultado}), 200


@app.route("/temperatura/<int:id>", methods=["GET"])
def obter_temperatura(id):
    leitura = next((l for l in leituras if l["id"] == id), None)
    if leitura is None:
        return jsonify({"erro": f"Leitura {id} não encontrada"}), 404
    return jsonify(leitura), 200


# ── Entry point ───────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 50)
    print(" API Flask — Armazenamento de Temperatura IoT")
    print(" Rodando em http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True, host="0.0.0.0", port=5000)
