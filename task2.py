"""Task 2: Compare exact unique IP counting with HyperLogLog.

This module will load IP addresses from JSON log lines and compare exact unique
counting with an approximate HyperLogLog-based method.
"""

import json
import time

# Required package:
# pip install hyperloglog
from hyperloglog import HyperLogLog


def load_ip_addresses(file_path):
    """Load IP addresses from a log file."""
    ip_addresses = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            try:
                log_entry = json.loads(line)
            except json.JSONDecodeError:
                continue

            if "remote_addr" in log_entry:
                ip_addresses.append(log_entry["remote_addr"])

    return ip_addresses


def exact_count(ip_addresses):
    """Count unique IP addresses exactly."""
    return len(set(ip_addresses))


def hyperloglog_count(ip_addresses):
    """Estimate unique IP addresses with HyperLogLog."""
    hll = HyperLogLog(0.01)

    for ip_address in ip_addresses:
        hll.add(ip_address)

    return len(hll)


def compare_methods(file_path):
    """Compare exact and HyperLogLog counting methods."""
    ip_addresses = load_ip_addresses(file_path)

    start_time = time.perf_counter()
    unique_ip_count = exact_count(ip_addresses)
    exact_time = time.perf_counter() - start_time

    start_time = time.perf_counter()
    estimated_ip_count = hyperloglog_count(ip_addresses)
    hyperloglog_time = time.perf_counter() - start_time

    print("Результати порівняння:")
    print()
    print(f"{'':<28}{'Точний підрахунок':<20}{'HyperLogLog':<12}")
    print(f"{'Унікальні елементи':<28}{unique_ip_count:<20}{estimated_ip_count:<12}")
    print(f"{'Час виконання (сек.)':<28}{exact_time:<20.6f}{hyperloglog_time:<12.6f}")


if __name__ == "__main__":
    compare_methods("lms-stage-access.log")
