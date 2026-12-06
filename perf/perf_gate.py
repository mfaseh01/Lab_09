import json
import os
import sys


with open("perf/baseline.json") as input_file:
    baseline = json.load(input_file)
with open("perf/current.json") as input_file:
    current = json.load(input_file)

p95_limit = float(os.environ.get("P95_THRESHOLD_PERCENT", "10"))
p99_limit = float(os.environ.get("P99_THRESHOLD_PERCENT", "20"))
memory_limit = float(os.environ.get("PEAK_MEMORY_THRESHOLD_PERCENT", "15"))

checks = [
    (
        "p95",
        baseline["p95_ms"],
        current["p95_ms"],
        p95_limit,
    ),
    (
        "p99",
        baseline.get("p99_ms", baseline["p95_ms"]),
        current.get("p99_ms", current["p95_ms"]),
        p99_limit,
    ),
    (
        "peak memory",
        baseline.get("peak_memory_bytes", 0),
        current.get("peak_memory_bytes", 0),
        memory_limit,
    ),
]

failures = []
for name, base_value, current_value, limit in checks:
    allowed = base_value * (1 + limit / 100)
    if current_value > allowed:
        failures.append(
            f"{name}: baseline={base_value:.3f}, current={current_value:.3f}, "
            f"limit={limit:.1f}%"
        )

if failures:
    print("Performance gate failed")
    for failure in failures:
        print(failure)
    sys.exit(1)

print("Performance OK")
