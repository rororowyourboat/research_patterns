# Which candidates should a search keep?

[Plan recorded before results](plan.md) · [Evolution study](../../studies/05-evolution.md) · [Paper notes](../../papers/evolution.md)

Pack 6, 12 or 21 disjoint open disks inside a unit square and maximize the sum of their radii. This is a numerical experiment motivated by Problem 6.36 in the [AlphaEvolve mathematical study](https://arxiv.org/pdf/2511.02864v3). It tests retention policies using ordinary random proposals and linear programming. There are no language model calls.

## Result

**Sharing the best four candidates helped early. Keeping four independent lines of search sometimes caught up or overtook them.** We ran 24 paired seeds for each size, four policies and 8,192 evaluations per run. All 288 final witnesses passed the [independent checker](audit.py). The [raw results](results.jsonl) include the coordinates, radii and best scores at eight checkpoints.

![Search progress by disk count and best checked packing for each size](packing.png)

Each curve shows a mean over seeds. The lower panels show individual best outcomes. Their policy need not be the one with the highest mean. The vertical axes differ by problem size.

| Disks | Fresh | Greedy | Four chains | Elite archive | Final elite minus four chains | Elite wins / ties / losses |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 0.9804 | 1.0962 | 1.1287 | 1.1003 | −0.0284 | 8 / 0 / 16 |
| 12 | 1.2941 | 1.5912 | 1.5971 | 1.5907 | −0.0064 | 11 / 0 / 13 |
| 21 | 1.6250 | 2.1088 | 2.1112 | 2.1287 | +0.0175 | 15 / 0 / 9 |

At 64 evaluations, the elite archive beat the four chains in 21, 22 and 22 of the 24 seeds respectively. At the final budget, the exploratory paired 95% bootstrap intervals for the difference were [−0.0472, −0.0108], [−0.0265, +0.0124] and [−0.0015, +0.0366]. Only the six-disk interval excludes zero. See the [analysis note](plan.md) for when we added intervals and how we computed them.

**What we learned.** A quick trial could have led us to recommend sharing for every size. Keep a baseline alive long enough to compare at the intended budget. Sharing can displace lineages, but these runs did not record ancestry. The observed reversal cannot establish why it happened. This is evidence about these specific numerical policies. Transfer to LLM agents is a hypothesis.

**What a reviewer can independently establish.** The best final scores are 1.18084199, 1.69012859 and 2.22629893 respectively. These are feasible lower bounds, without a claim of optimality or novelty. Checking one witness is sufficient to establish a bound. Checking the policy comparison additionally requires the trial plan, all seeds and trajectories. This distinction illustrates [Unified v3's evidence question](../../connections/unified-v3.md).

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
