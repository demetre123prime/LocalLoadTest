# LocalLoadTest

A small, **localhost-only** learning project for measuring the response time and basic resource use of a demo HTTP server you run on your own computer. Includes a browser dashboard.

This is not a DDoS tool. It deliberately has no configurable remote target, UDP/TCP flood mode, proxy support, spoofing, or high-concurrency mode.

## Safety limits

- The demo server binds only to `127.0.0.1`.
- The dashboard benchmark target is fixed to `http://127.0.0.1:8000/health`.
- Requests are sequential, with a hard maximum of 100 per run.
- A 50 ms pause is added between requests; each request has a 2-second timeout.
- Only test software and systems you own or have explicit permission to test.

## Setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux/macOS**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Open the GUI dashboard

Start the server:

```bash
python server.py
```

Then open **http://127.0.0.1:8000** in your browser. Choose 1–100 requests and click **Run local test**. The dashboard displays successes, failures, response times, approximate throughput, and sampled CPU/RAM usage.

Stop the server with Ctrl+C.

## Optional command-line benchmark

The original command-line benchmark remains available:

```bash
python benchmark.py --requests 50
```

## License

MIT
