# Circle packing experiment plan

The comparison uses [Problem 6.36](https://arxiv.org/pdf/2511.02864v3) restricted to the unit square. At each proposal we optimize the radii for a set of centers. The objective is to maximize their sum subject to containment and pairwise disjoint interiors. This isolates retention and restart policies under a common scoring algorithm.

Before the full run we timed 128 proposals per policy on seed 0 to size the run. The study uses disjoint seeds 1–24, with sizes 6, 12 and 21. Each policy gets 8,192 evaluations per pair of size and seed. The initial proposal is shared across all policies. Two policies also share the first four. The trial unit is the whole run, not a disk or an intermediate evaluation.

- Fresh draws all centers independently each time.
- Greedy retains the best configuration and perturbs a single center.
- Four chains alternate among four independent incumbents. Each keeps only its own improvements.
- Elite alternates among the four highest scoring configurations so far, ordered by rank. Descendants can displace other lineages. There is no explicit diversity reward.

Primary comparison is elite versus four chains at the final budget, paired by seed within each size. Report mean difference in radius sum and win/tie/loss counts. Compare greedy and fresh as secondary baselines and inspect learning curves. Hypothesis before running the full comparison: elite improves early scores by sharing improvements but may lose at larger budgets if the archive fills with near duplicates. This experiment measures scores, not genealogical diversity.

Verify every final certificate using exact integer inequalities independently of the numerical optimizer. Report all failures. No claim of optimality, discovery of a record or replication of an LLM experiment is intended. If time is insufficient, retain completed paired blocks only and disclose truncation.

## Analysis addition after partial results

We added exploratory paired bootstrap intervals after seeing interim results. Within each size and checkpoint, resample the seed differences with replacement 10,000 times using Python Random(2026). Report the 250th and 9,750th ordered mean differences. These intervals describe variation over seeds for the chosen generator. They do not account for multiple comparisons or transfer to other problems. The primary final-budget comparison, number of seeds, policies and budgets remain unchanged.
