import os
import subprocess
import sys

import joblib
import pandas as pd


FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits",
]


def run_git(arguments):
    return subprocess.run(
        arguments, capture_output=True, text=True, check=True
    ).stdout


def diff_features(base):
    try:
        out = run_git(["git", "diff", "--numstat", f"{base}...HEAD"])
    except (subprocess.CalledProcessError, FileNotFoundError):
        out = ""

    files = lines = deps = 0
    for row in out.splitlines():
        added, deleted, path = row.split("\t", 2)
        files += 1
        if added != "-":
            lines += int(added) + int(deleted)
            if path == "requirements.txt":
                deps += int(added)

    try:
        trend_output = run_git(
            ["git", "log", "-20", "--format=%ct", "--", "tests"]
        ).strip()
        timestamps = [int(value) for value in trend_output.splitlines() if value]
        test_duration_trend = (
            max(0.0, (len(timestamps) - 10) / 10.0) if timestamps else 0.0
        )
    except (subprocess.CalledProcessError, FileNotFoundError, ValueError):
        test_duration_trend = 0.0

    try:
        author = run_git(
            ["git", "log", "-30", "--format=%an"]
        ).strip().splitlines()
        author_recent_commits = len(author)
    except (subprocess.CalledProcessError, FileNotFoundError):
        author_recent_commits = 0

    return {
        "files_changed": files,
        "lines_changed": lines,
        "deps_updated": deps,
        "test_duration_trend": round(test_duration_trend, 3),
        "author_recent_commits": author_recent_commits,
    }


def level_for(probability):
    if probability < 0.30:
        return "LOW"
    if probability < 0.60:
        return "MEDIUM"
    return "HIGH"


base = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
feats = diff_features(base)
model = joblib.load("ml/model.joblib")
values = pd.DataFrame([feats], columns=FEATURES)
probability = float(model.predict_proba(values)[0][1])
level = level_for(probability)

if hasattr(model, "coef_"):
    contributions = sorted(
        zip(FEATURES, model.coef_[0] * values.iloc[0].values),
        key=lambda item: item[1],
        reverse=True,
    )
else:
    contributions = sorted(
        zip(FEATURES, model.feature_importances_), key=lambda item: item[1], reverse=True
    )

reasons = [f"{name}={feats[name]}" for name, _ in contributions[:2]]
print(f"Build risk: {level} ({probability:.2f})")
print("Top reasons: " + ", ".join(reasons))

with open("risk_comment.md", "w") as output:
    output.write(f"## Build risk: {level} ({probability:.2f})\n\n")
    output.write("| Feature | Value |\n|---|---|\n")
    for name in FEATURES:
        output.write(f"| {name} | {feats[name]} |\n")
    output.write("\nTop reasons:\n")
    for reason in reasons:
        output.write(f"- {reason}\n")

with open("risk_level.txt", "w") as output:
    output.write(level)

github_output = os.environ.get("GITHUB_OUTPUT")
if github_output:
    with open(github_output, "a") as output:
        output.write(f"level={level}\n")
