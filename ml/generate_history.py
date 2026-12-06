import numpy as np
import pandas as pd


rng = np.random.default_rng(42)
n = 600
df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
    "test_duration_trend": rng.normal(0.0, 0.20, n).round(3),
    "author_recent_commits": rng.integers(0, 30, n),
})
score = (
    0.04 * df["files_changed"]
    + 0.0015 * df["lines_changed"]
    + 0.25 * df["deps_updated"]
    + 0.45 * df["test_duration_trend"]
    + 0.03 * df["author_recent_commits"]
    - 3.2
    + rng.normal(0.0, 0.25, n)
)
probability = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < probability).astype(int)
df.to_csv("ml/build_history.csv", index=False)

test_runs = []
for test_number in range(1, 6):
    fail_chance = [0.0, 0.0, 0.30, 0.40, 0.45][test_number - 1]
    for run in range(1, 21):
        result = "fail" if rng.random() < fail_chance else "pass"
        test_runs.append({"test": f"test_{test_number}", "run": run, "result": result})
pd.DataFrame(test_runs).to_csv("ml/test_runs.csv", index=False)
