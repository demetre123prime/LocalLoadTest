"""Local-only demo server and dashboard for safe performance measurements."""
import os
import statistics
import threading
import time
import urllib.error
import urllib.request

import psutil
from flask import Flask, jsonify, render_template, request

PORT = int(os.environ.get("PORT", "8000"))
TARGET = f"http://127.0.0.1:{PORT}/health"

app = Flask(__name__)
benchmark_lock = threading.Lock()
rate_lock = threading.Lock()
last_run_by_ip = {}
MAX_REQUESTS = 100
TIMEOUT_SECONDS = 2
MIN_SECONDS_BETWEEN_RUNS = 60


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify(status="healthy")


@app.post("/api/benchmark")
def run_benchmark():
    # Fixed loopback target, strict request cap, sequential requests only.
    if not benchmark_lock.acquire(blocking=False):
        return jsonify(error="A local test is already running."), 409
    try:
        payload = request.get_json(silent=True) or {}
        count = payload.get("requests", 20)
        if isinstance(count, bool) or not isinstance(count, int) or not 1 <= count <= MAX_REQUESTS:
            return jsonify(error="requests must be a whole number from 1 to 100."), 400

        client_ip = request.remote_addr or "unknown"
        now = time.monotonic()
        with rate_lock:
            previous = last_run_by_ip.get(client_ip)
            if previous is not None and now - previous < MIN_SECONDS_BETWEEN_RUNS:
                wait = int(MIN_SECONDS_BETWEEN_RUNS - (now - previous))
                return jsonify(error=f"Please wait about {wait} seconds before running another test."), 429
            last_run_by_ip[client_ip] = now

        latencies = []
        successes = 0
        failures = 0
        request_bytes_estimate = 0
        response_body_bytes = 0
        started = time.perf_counter()

        for _ in range(count):
            req = urllib.request.Request(
                TARGET,
                headers={
                    "User-Agent": "LocalLoadTest/1.0",
                    "Connection": "close",
                    "Accept": "*/*",
                },
            )
            # Approximate HTTP request-line and explicitly configured header bytes.
            request_bytes_estimate += len(
                (
                    f"GET /health HTTP/1.1\r\n"
                    f"Host: 127.0.0.1:{PORT}\r\n"
                    "User-Agent: LocalLoadTest/1.0\r\n"
                    "Connection: close\r\n"
                    "Accept: */*\r\n\r\n"
                ).encode("utf-8")
            )
            before = time.perf_counter()
            try:
                with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as response:
                    body = response.read(4096)
                    response_body_bytes += len(body)
                    if response.status == 200:
                        successes += 1
                    else:
                        failures += 1
            except (urllib.error.URLError, TimeoutError, OSError):
                failures += 1
            latencies.append((time.perf_counter() - before) * 1000)
            time.sleep(0.05)

        elapsed = time.perf_counter() - started
        memory = psutil.virtual_memory()
        return jsonify(
            target=TARGET,
            requests=count,
            successes=successes,
            failures=failures,
            elapsed_seconds=elapsed,
            mean_ms=statistics.mean(latencies),
            median_ms=statistics.median(latencies),
            max_ms=max(latencies),
            requests_per_second=successes / elapsed if elapsed else 0,
            latencies_ms=latencies,
            request_bytes_estimate=request_bytes_estimate,
            response_body_bytes=response_body_bytes,
            cpu_percent=psutil.cpu_percent(interval=0.2),
            ram_percent=memory.percent,
        )
    finally:
        benchmark_lock.release()


if __name__ == "__main__":
    # Local runs stay on loopback. Hosted WSGI servers bind using their platform config.
    hosted = bool(os.environ.get("RENDER"))
    host = "0.0.0.0" if hosted else "127.0.0.1"
    print(f"Dashboard listening on {host}:{PORT}")
    app.run(host=host, port=PORT, threaded=True)
