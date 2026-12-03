"""Small, bounded HTTP benchmark. Hard-coded to localhost by design."""
import argparse
import statistics
import time
import urllib.error
import urllib.request

TARGET = "http://127.0.0.1:8000/health"
MAX_REQUESTS = 100
TIMEOUT_SECONDS = 2

def main():
    parser = argparse.ArgumentParser(description="Measure the local demo server only.")
    parser.add_argument("--requests", type=int, default=20,
                        help="Number of sequential requests (1-100; default: 20)")
    args = parser.parse_args()

    if not 1 <= args.requests <= MAX_REQUESTS:
        parser.error(f"--requests must be between 1 and {MAX_REQUESTS}")

    durations = []
    successes = 0
    failures = 0
    started = time.perf_counter()

    for _ in range(args.requests):
        request = urllib.request.Request(TARGET, headers={"User-Agent": "LocalLoadTest/1.0"})
        before = time.perf_counter()
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                response.read(4096)
                if response.status == 200:
                    successes += 1
                else:
                    failures += 1
        except (urllib.error.URLError, TimeoutError, OSError):
            failures += 1
        durations.append((time.perf_counter() - before) * 1000)

    elapsed = time.perf_counter() - started
    print(f"Target: {TARGET}")
    print(f"Requests: {args.requests} (sequential; hard cap {MAX_REQUESTS})")
    print(f"Successes: {successes} | Failures: {failures}")
    print(f"Elapsed: {elapsed:.2f}s")
    if durations:
        print(f"Mean latency: {statistics.mean(durations):.1f} ms")
        print(f"Median latency: {statistics.median(durations):.1f} ms")
        print(f"Approx. throughput: {successes / elapsed:.2f} successful requests/s")

if __name__ == "__main__":
    main()
