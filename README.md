# LocalLoadTest

A small, **localhost-only** learning project for measuring the response time and basic resource use of a demo HTTP server you run on your own computer.

This is not a DDoS tool. It deliberately has no configurable remote target, UDP/TCP flood mode, proxy support, spoofing, or high-concurrency mode.

## Safety limits

- The demo server binds only to `127.0.0.1`.
- The benchmark target is fixed to `http://127.0.0.1:8000/health`.
- Requests are sequential, with a hard maximum of 100 per run.
- Each request has a 2-second timeout.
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

## Run

Terminal 1 — start the local server:

```bash
python server.py
```

Terminal 2 — run a small benchmark:

```bash
python benchmark.py
```

Optionally choose a request count from 1 to 100:

```bash
python benchmark.py --requests 50
```

Terminal 3 — monitor CPU and RAM:

```bash
python monitor.py
```

Stop the server and monitor with Ctrl+C.

## What it reports

- Successful and failed requests
- Total elapsed time
- Mean and median response latency
- Approximate successful requests per second
- Local CPU and RAM usage

## Troubleshooting

If the benchmark cannot connect, make sure `python server.py` is still running and that it prints `http://127.0.0.1:8000`.

## License

MIT
