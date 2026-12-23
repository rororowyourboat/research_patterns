"""Audit certificates independently of NumPy, SciPy and the search implementation."""
import argparse
from itertools import combinations, product
import json
from pathlib import Path
from statistics import mean
from random import Random

UNIT = 100_000_000
POLICIES = ("fresh", "greedy", "four_chains", "elite")
SIZES = (6, 12, 21)
CHECKS = (1, 4, 16, 64, 256, 1024, 4096, 8192)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def score(disks):
    for x, y, r in disks:
        require(all(type(v) is int for v in (x, y, r)), "noninteger disk")
        require(r > 0, "nonpositive radius")
        require(r <= x <= UNIT - r and r <= y <= UNIT - r, "wall violation")
    for (x, y, r), (u, v, s) in combinations(disks, 2):
        require((x - u)**2 + (y - v)**2 >= (r + s)**2, "overlap")
    return sum(r for _, _, r in disks)


def validate(paths, partial=False):
    runs = {}
    for path in paths:
        for line in path.read_text().splitlines():
            row = json.loads(line)
            key = row["n"], row["seed"], row["policy"]
            n, seed, policy = key
            require(key not in runs, f"duplicate {key}")
            require(n in SIZES and 1 <= seed <= 24 and policy in POLICIES, f"unexpected {key}")
            require(row["budget"] == 8192 and len(row["disks"]) == n, f"shape {key}")
            trace = row["trace"]
            require(set(trace) == set(map(str, CHECKS)), f"checkpoints {key}")
            vals = [trace[str(k)] for k in CHECKS]
            require(vals == sorted(vals), f"nonmonotone {key}")
            require(score(row["disks"]) == vals[-1], f"score {key}")
            runs[key] = row
    require(bool(runs), "no data")
    expected = set(product(SIZES, range(1, 25), POLICIES))
    if not partial:
        require(set(runs) == expected, f"missing {len(expected - set(runs))} runs")
    for n, seed, policy in runs:
        reference = runs[n, seed, "fresh"]["trace"]
        trace = runs[n, seed, policy]["trace"]
        require(trace["1"] == reference["1"], "initial score mismatch")
        if policy != "greedy":
            require(trace["4"] == reference["4"], "initial batch mismatch")
    return runs


def bootstrap(diffs):
    """Exploratory percentile interval from independent seed pairs within one size."""
    rng = Random(2026)
    n = len(diffs)
    means = sorted(sum(rng.choices(diffs, k=n)) / (n * UNIT) for _ in range(10000))
    return means[249], means[9749]


def summarize(runs):
    print(f"{len(runs)} verified witnesses")
    print("size policy        mean sum at each evaluation budget")
    print(" " * 18, " ".join(f"{k:>7}" for k in CHECKS))
    for n in SIZES:
        seeds = [s for s in range(1, 25) if all((n, s, p) in runs for p in POLICIES)]
        if not seeds:
            continue
        for name in POLICIES:
            data = [runs[n, s, name] for s in seeds]
            means = [mean(r["trace"][str(k)] for r in data) / UNIT for k in CHECKS]
            print(f"{n:4} {name:13}", " ".join(f"{s:7.4f}" for s in means))

        def compare(k):
            def value(s, policy):
                return runs[n, s, policy]["trace"][str(k)]
            diffs = [value(s, "elite") - value(s, "four_chains") for s in seeds]
            counts = [sum((v > 0) - (v < 0) == sign for v in diffs) for sign in (1, 0, -1)]
            lo, hi = bootstrap(diffs)
            print(f"{n:4} elite minus four chains at {k:4}: {mean(diffs)/UNIT:+.6f}, "
                  f"W/T/L {counts}, paired interval [{lo:+.6f}, {hi:+.6f}]")

        compare(64)
        compare(8192)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("paths", nargs="+", type=Path)
    p.add_argument("--partial", action="store_true", help="permit unfinished pilot results")
    args = p.parse_args()
    summarize(validate(args.paths, args.partial))
