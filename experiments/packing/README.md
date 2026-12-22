# Which candidates should a search keep?

[Plan recorded before results](plan.md) · [Evolution study](../../studies/05-evolution.md) · [Paper notes](../../papers/evolution.md)

Pack 6, 12 or 21 disjoint open disks inside a unit square and maximize the sum of their radii. This is a numerical experiment motivated by Problem 6.36 in the [AlphaEvolve mathematical study](https://arxiv.org/pdf/2511.02864v3). It tests retention policies using ordinary random proposals and linear programming. There are no language model calls.

## Mechanism

For fixed centers, each disk radius is bounded above by the distance to the closest wall. Each pair of radii must sum to at most the distance between centers. Maximizing the sum subject to these inequalities is a linear program.

Centers lie on an integer grid scaled by 100,000,000. We round pair distances down with integer square roots and truncate positive optimized radii to integers. This restricts the feasible set slightly. Inspection of a stored witness needs only exact integer arithmetic. An independent checker squares both sides of each pairwise inequality and verifies every wall bound. The stored radii certify an achievable lower bound, even if the optimizer missed a better configuration.

Each local proposal moves one randomly chosen center, using Gaussian noise with a scale sampled uniformly in log space from 10^−3.5 to 10^−0.5 square widths. Centers are clipped to the grid interior. Radii are recomputed for every proposal. Fresh starts redraw all centers. Search policies share per-step random seeds. First scores match across all policies and the first four proposals match across fresh starts, four chains and the elite archive.

## Reproduction

Run from this directory with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. The figure also requires Matplotlib. Solver and platform differences may affect the trajectory when scores nearly tie. The audit needs only the standard library.

```sh
python audit.py results.jsonl
python plot.py
```

To rerun search, write to a separate file. The full run solves up to 2,359,296 small linear programs. A smoke test uses a smaller budget and is excluded from the full audit.

```sh
python search.py --sizes 6 --seeds 1 --budget 16
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python search.py --start 1 --seeds 24 --budget 8192 > rerun.jsonl
python audit.py rerun.jsonl
```

The original run split seeds 1–12 and 13–24 across two concurrent processes. Each output line stores size, seed, policy, evaluation budget, running best at checkpoints, final best disks as integer triples (x, y, radius), and elapsed seconds. The audit checks completeness, common starts, monotone traces and the final witnesses. Intermediate coordinates are not stored. A full rerun is needed to reconstruct them.
