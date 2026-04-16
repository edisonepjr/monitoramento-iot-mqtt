# 🌡 IoT — Monitoramento de Temperatura com MQTT + Flask

## Arquivos do Projeto

| Arquivo | Descrição |
|---|---|
| `publisher.py` | Simula um sensor que publica temperatura via MQTT |
| `subscriber.py` | Recebe dados MQTT e repassa para a API Flask |
| `api_flask.py` | API REST para armazenar as leituras |
| `dashboard.html` | Dashboard de visualização (abre no navegador) |
| `requirements.txt` | Dependências Python |

---

## ▶ Como Executar (passo a passo)

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Abrir 3 terminais no VS Code

**Terminal 1 — API Flask**
```bash
python api_flask.py
```

**Terminal 2 — Subscriber MQTT**
```bash
python subscriber.py
```

**Terminal 3 — Publisher MQTT (sensor simulado)**
```bash
python publisher.py
```

### 3. Abrir o Dashboard
- Abra o arquivo `dashboard.html` diretamente no navegador  
- Ou use a extensão **Live Server** do VS Code para servir o arquivo

---

## 🔗 Arquitetura

```
[publisher.py]        [broker.hivemq.com]       [subscriber.py]
  Sensor simulado  ──►  Broker MQTT público  ──►  Recebe e exibe
  (a cada 5s)                                      │
                                                   ▼
                                           [api_flask.py]
                                           POST /temperatura
                                                   │
                                                   ▼
                                           [dashboard.html]
                                           GET  /temperatura
                                           (polling a cada 5s)
```

---

## 📡 Endpoints da API

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/status` | Health-check da API |
| `POST` | `/temperatura` | Salva nova leitura |
| `GET` | `/temperatura` | Lista todas as leituras |
| `GET` | `/temperatura/<id>` | Retorna uma leitura específica |

---

## 💡 Observações

- O broker utilizado é público (`broker.hivemq.com`) — não requer conta
- Os dados são armazenados em memória (reiniciar a API limpa o histórico)
- O dashboard funciona em **modo demo** mesmo sem a API rodando
- Cada sensor publica dados a cada **5 segundos** conforme solicitado
