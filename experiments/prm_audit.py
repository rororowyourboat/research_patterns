"""Audit precomputed PRM800K phase-2 annotations. No training or model calls."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

DIGEST = "6b172efa884ac8341a946dd82e06947c135b7254109fb3f7aa907c715d98aaad"


def read(path):
    data = path.read_bytes()
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("Unexpected data version. See experiments/README.md.")
    return [json.loads(line) for line in data.splitlines()]


def deduplicate(rows):
    groups = defaultdict(list)
    for row in rows:
        q = row["question"]
        key = q["problem"], tuple(q["pre_generated_steps"]), q["pre_generated_answer"]
        groups[key].append(row)
    for group in groups.values():
        labels = {row["label"]["finish_reason"] for row in group}
        labels.discard("give_up")
        if len(labels) > 1:
            raise ValueError("Conflicting decisive annotations")
        q = group[0]["question"].copy()
        q["pre_generated_verifier_score"] = mean(
            row["question"]["pre_generated_verifier_score"] for row in group)
        yield q, next(iter(labels), "give_up")


def summarize(items):
    counts = Counter()
    for q, label in items:
        exact = q["pre_generated_answer"] == q["ground_truth_answer"]
        counts[label, exact] += 1
    for label in ("solution", "found_error", "give_up"):
        print(f"{label:12} {counts[label, True]:4} exact {counts[label, False]:4} different")


def matches(q):
    return q.get("grade_key", q["pre_generated_answer"] == q["ground_truth_answer"])


def vote_key(q):
    return q.get("vote_key", q["pre_generated_answer"])


def weights(pool, method):
    answers = Counter(vote_key(q) for q, _ in pool)
    scores = {
        "uniform": lambda q: 1,
        "plurality": lambda q: answers[vote_key(q)],
        "verifier": lambda q: q["pre_generated_verifier_score"],
    }
    values = [scores[method](q) for q, _ in pool]
    best = max(values)
    # Ties between candidates get equal probability.
    return [int(v == best) / values.count(best) for v in values]


def compare(items):
    banks = defaultdict(list)
    for q, label in items:
        banks[q["problem"]].append((q, label))
    print(f"{len(banks)} problems, {sum(map(len, banks.values()))} unique proposals")
    outcomes = {}
    metric = "normalized" if "grade_key" in items[0][0] else "exact"
    for method in ("uniform", "plurality", "verifier", "oracle"):
        metrics = []
        for pool in banks.values():
            if method == "oracle":
                # Evaluate two distinct ceilings. Neither is a deployable selector.
                metrics.append([int(any(label == "solution" for _, label in pool)),
                                int(any(matches(q)
                                        for q, _ in pool)), 0])
                continue
            w = weights(pool, method)
            accepted = sum(p for p, (_, label) in zip(w, pool) if label == "solution")
            exact = sum(p for p, (q, _) in zip(w, pool)
                        if matches(q))
            unknown = sum(p for p, (_, label) in zip(w, pool) if label == "give_up")
            metrics.append((accepted, exact, unknown))
        outcomes[method] = metrics
        yes, match, uncertain = map(mean, zip(*metrics))
        print(f"{method:10} solution {yes:.2%}  {metric} {match:.2%}  "
              f"solution or unknown {yes + uncertain:.2%}" if method != "oracle"
              else f"ceilings   solution {yes:.2%}  {metric} {match:.2%}")


    from random import Random
    rng = Random(2026)
    for index, label in enumerate(("solution", metric)):
        diffs = [a[index] - b[index] for a, b in zip(
            outcomes["verifier"], outcomes["plurality"])]
        resamples = sorted(sum(rng.choices(diffs, k=len(diffs))) / len(diffs)
                           for _ in range(10000))
        print(f"verifier minus plurality ({label}): {mean(diffs):+.2%}, "
              f"paired bootstrap [{resamples[249]:+.2%}, {resamples[9749]:+.2%}]")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    rows = read(parser.parse_args().file)
    print("All annotations")
    summarize((r["question"], r["label"]["finish_reason"]) for r in rows)
    unique = list(deduplicate(rows))
    print("Unique proposals")
    summarize(unique)
    compare(unique)
