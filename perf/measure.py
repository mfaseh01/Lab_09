import json
import sys
import time
import tracemalloc

from app.orders import parse_orders


SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(5000)]
times = []

tracemalloc.start()
for _ in range(200):
    start = time.perf_counter()
    parse_orders(SAMPLE)
    times.append((time.perf_counter() - start) * 1000)
_, peak_memory = tracemalloc.get_traced_memory()
tracemalloc.stop()

times.sort()
p95 = times[int(0.95 * len(times)) - 1]
p99 = times[int(0.99 * len(times)) - 1]
result = {
    "p95_ms": p95,
    "p99_ms": p99,
    "peak_memory_bytes": peak_memory,
}

with open(sys.argv[1], "w") as output:
    json.dump(result, output)
print(
    f"p95={p95:.3f} ms p99={p99:.3f} ms "
    f"peak_memory={peak_memory} bytes -> {sys.argv[1]}"
)
