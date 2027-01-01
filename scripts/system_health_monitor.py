import psutil
import logging
import time
import os
from datetime import datetime

# Configurable threshold values
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 85
CHECK_INTERVAL = 10

# Logging configuration
logging.basicConfig(
    filename="system_health.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def check_threshold(resource, usage, threshold):
    if usage >= threshold:
        message = f"ALERT: {resource} usage is high: {usage}%"
        print(message)
        logging.warning(message)


def monitor_system():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage(os.path.abspath(os.sep)).percent
    processes = len(psutil.pids())

    print("\n" + "=" * 45)
    print("       SYSTEM HEALTH MONITOR")
    print("=" * 45)

    print(f"Time              : {datetime.now():%Y-%m-%d %H:%M:%S}")
    print(f"CPU Usage         : {cpu}%")
    print(f"Memory Usage      : {memory}%")
    print(f"Disk Usage        : {disk}%")
    print(f"Running Processes : {processes}")

    logging.info(
        f"CPU: {cpu}% | RAM: {memory}% | "
        f"Disk: {disk}% | Processes: {processes}"
    )

    print("\n--- System Alerts ---")

    check_threshold("CPU", cpu, CPU_THRESHOLD)
    check_threshold("Memory", memory, MEMORY_THRESHOLD)
    check_threshold("Disk", disk, DISK_THRESHOLD)

    if (
        cpu < CPU_THRESHOLD
        and memory < MEMORY_THRESHOLD
        and disk < DISK_THRESHOLD
    ):
        print("All monitored resources are healthy.")

    print("=" * 45)


if __name__ == "__main__":
    print("System monitoring started.")
    print("Press Ctrl+C to stop monitoring.")

    try:
        while True:
            monitor_system()
            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\nMonitoring stopped successfully.")
        logging.info("System monitoring stopped.")
        