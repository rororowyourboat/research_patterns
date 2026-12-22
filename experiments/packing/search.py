"""Fixed-budget search for disjoint disks in the unit square. See README.md."""
import argparse
import json
from math import isqrt
from random import Random
from time import monotonic

import numpy as np
from scipy.optimize import linprog

GRID = 10**8
POLICIES = ("fresh", "greedy", "four_chains", "elite")
CHECKPOINTS = (1, 4, 16, 64, 256, 1024, 4096, 8192)


class Radii:
    """Optimize radii at fixed centers. Return an integer-grid certificate."""

    def __init__(self, n):
        self.pairs = [(i, j) for i in range(n) for j in range(i)]
        self.A = np.zeros((len(self.pairs), n))
        for row, (i, j) in enumerate(self.pairs):
            self.A[row, [i, j]] = 1
        self.cost = -np.ones(n)

    def evaluate(self, centers):
        bounds = [min(x, y, GRID - x, GRID - y) for x, y in centers]
        distances = [isqrt((centers[i][0] - centers[j][0])**2 +
                           (centers[i][1] - centers[j][1])**2)
                     for i, j in self.pairs]
        if min(distances) < 2:
            return 0, []
        result = linprog(self.cost, self.A, distances, bounds=[(1, b) for b in bounds],
                         method="highs")
        if not result.success:
            raise RuntimeError(result.message)
        radii = [int(v) for v in result.x]
        assert all(1 <= r <= b for r, b in zip(radii, bounds))
        assert all(radii[i] + radii[j] <= d for (i, j), d in zip(self.pairs, distances))
        return sum(radii), radii


def candidate(n, parent, rng):
    if parent is None:
        return [(rng.randrange(1, GRID), rng.randrange(1, GRID)) for _ in range(n)]
    centers = parent.copy()
    i = rng.randrange(n)
    # Vary the step scale over three orders of magnitude.
    width = GRID * 10**rng.uniform(-3.5, -0.5)
    centers[i] = tuple(max(1, min(GRID - 1, round(x + rng.gauss(0, width))))
                       for x in centers[i])
    return centers


def run(n, seed, budget, policy):
    start = monotonic()
    evaluator = Radii(n)
    pool = []
    best = 0
    trace = {}
    for t in range(budget):
        # The same proposal randomness and initial points are available across policies.
        rng = Random((n << 64) + (seed << 32) + t)
        slot = t % 4
        parent = None
        if policy == "greedy" and pool:
            parent = pool[0][1]
        if policy == "four_chains" and t >= 4:
            parent = pool[slot][1]
        if policy == "elite" and t >= 4:
            parent = pool[slot][1]
        centers = candidate(n, parent, rng)
        score, radii = evaluator.evaluate(centers)
        if score > best:
            best = score
            disks = [[x, y, r] for (x, y), r in zip(centers, radii)]
        if policy == "elite":
            pool.append((score, centers))
            pool.sort(key=lambda x: -x[0])
            del pool[4:]
        elif policy in ("greedy", "four_chains"):
            index = 0 if policy == "greedy" else slot
            if len(pool) <= index:
                pool.append((score, centers))
            elif score > pool[index][0]:
                pool[index] = score, centers
        if t + 1 in CHECKPOINTS or t + 1 == budget:
            trace[t + 1] = best
    return dict(n=n, seed=seed, policy=policy, budget=budget, trace=trace, disks=disks,
                seconds=round(monotonic() - start, 3))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--sizes", nargs="+", type=int, default=[6, 12, 21])
    p.add_argument("--seeds", type=int, default=24)
    p.add_argument("--budget", type=int, default=8192)
    p.add_argument("--start", type=int, default=0)
    args = p.parse_args()
    for seed in range(args.start, args.start + args.seeds):
        for n in args.sizes:
            for policy in POLICIES:
                print(json.dumps(run(n, seed, args.budget, policy)), flush=True)
