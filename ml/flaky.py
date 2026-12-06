import pandas as pd


df = pd.read_csv("ml/test_runs.csv").sort_values(["test", "run"])
df["fail"] = (df["result"] == "fail").astype(int)


def count_flips(results):
    return int(results.diff().fillna(0).ne(0).sum())


stats = (
    df.groupby("test")
    .agg(flip_count=("fail", count_flips), runs=("fail", "size"))
    .assign(flip_rate=lambda frame: frame["flip_count"] / (frame["runs"] - 1))
    .sort_values("flip_rate", ascending=False)
)
print(stats[["flip_count", "flip_rate"]].to_string())
with open("quarantine.txt", "w") as output:
    for test, row in stats.iterrows():
        if row["flip_rate"] >= 0.20:
            output.write(f"{test}\n")
