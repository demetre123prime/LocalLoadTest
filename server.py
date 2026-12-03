"""Local-only demo server for safe performance measurements."""
from flask import Flask, jsonify
from werkzeug.serving import make_server

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify(status="ok", message="LocalLoadTest demo server")

@app.get("/health")
def health():
    return jsonify(status="healthy")

if __name__ == "__main__":
    # Bind ONLY to loopback; do not change this to 0.0.0.0.
    print("Listening only on http://127.0.0.1:8000")
    app.run(host="127.0.0.1", port=8000, threaded=True)
