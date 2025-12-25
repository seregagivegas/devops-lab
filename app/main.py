from flask import Flask, jsonify
import socket
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Бизнес-метрика: количество запросов на /business
business_requests = Counter(
    'business_requests_total',
    'Total number of business requests'
)

@app.route("/")
def index():
    # hostname пригодится, чтобы на скрине было видно имя контейнера/хоста
    return f"Hello from {socket.gethostname()}"

@app.route("/health")
def health():
    return jsonify(status="ok")

@app.route("/business")
def business():
    business_requests.inc()
    return jsonify(result="some business result")

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

