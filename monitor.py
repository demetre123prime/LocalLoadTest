"""Print local CPU and memory usage once per second."""
import time
import psutil

def main():
    print("Monitoring this computer. Press Ctrl+C to stop.")
    try:
        while True:
            cpu = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            print(f"CPU: {cpu:5.1f}% | RAM: {memory.percent:5.1f}% "
                  f"({memory.used / 1024**3:.2f}/{memory.total / 1024**3:.2f} GiB)")
    except KeyboardInterrupt:
        print("\nStopped.")

if __name__ == "__main__":
    main()
