# LocalLoadTest

A small learning project with a browser dashboard for measuring response time and basic resource use of a demo HTTP server.

**This is not a DDoS tool.** The benchmark target is fixed to loopback (`127.0.0.1)); it has no remote-target field, flood modes, proxies, spoofing, or high-concurrency mode.

## Safety limits

- Fixed benchmark target: `http://127.0.0.1:8000/health`.
- Requests run sequentially, with a 50 ms pause between them.
- Hard maximum of 100 requests per run; 2-second request timeout.
- One test at a time and a 60-second per-client cooldown.
- The benchmark cannot be pointed at a public website or another device.

## Run locally

Python 3.10 or newer:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Open http://127.0.0.1:8000 in your browser. Select 1–100 requests and run the local test. Stop the server with Ctrl+C.

## Deploy the dashboard with Render

The repository includes `render.yaml` for Render Blueprint deployment.

1. Sign in to Render and choose **New → Blueprint**.
2. Connect GitHub and select `demetre123prime/LocalLoadTest`.
3. Confirm the service settings from `render.yaml` and deploy.
4. Render will provide a public HTTPS URL when the build finishes.

The hosted version measures the Render instance itself, **not your personal laptop**. The hosted dashboard is rate-limited to one test per client every 60 seconds. Keep the local version for measuring your own computer.

## License

MIT
