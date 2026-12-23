# Searching for tools that find constructions

[Experiment plan](../experiments/packing/plan.md) · [Parallel search](../studies/02-search.md)

## Novikov et al. · AlphaEvolve

[Technical report, v1](https://arxiv.org/pdf/2506.13131v1) · §§2.2–2.6, §3.1, §4 Figure 8.

There are two levels of search. A model edits a program. The program, when executed, searches for a mathematical object. The system can improve the procedure even if an individual output is unremarkable. Design the experiment so that one lucky random seed cannot stand in for an algorithm.

1. Sample a parent and other useful programs from a database.
2. Construct a prompt with context, previous scores and candidate code. Generate an edit.
3. Run cheap evaluation stages first. Advance promising candidates to expensive tests.
4. Preserve evaluated programs with their scores. Sampling from different groups helps preserve routes beyond the current best.
5. Run workers asynchronously and retain enough provenance to replay the strongest candidates.

The matrix multiplication study measures both the lowest rank found and the fraction of seeds that achieve it. These criteria distinguish a rare best result from repeatable performance. A reported construction uses 48 scalar multiplications for 4 × 4 complex matrices, compared with 49 for recursively applied Strassen. This compares a particular operation count, with a specified field. It does not establish lower runtime on hardware or optimality.

**Read the ablation before copying the architecture.** Figure 8 includes a control that repeatedly edits the same initial program. That is a stronger comparison than one initial attempt. It also tests removing prompt context, limiting model choice and, on tensor decomposition, restricting editable code or dropping prompt evolution. The plots use two problem families, three runs and aggregate task metrics. They do not establish that any particular archive size is generally best.

**Operational caveat.** A cheap stage can discard a candidate that scales well. Periodically promote a random sample of rejected candidates to estimate how often this happens. Charge for evaluator calls, including all seeds and rejected programs.

## Georgiev, Gómez-Serrano, Tao and Wagner · Mathematical Exploration and Discovery at Scale

[Paper, v3](https://arxiv.org/pdf/2511.02864v3) · discussion of 67 problems, Problem 6.36 and Figure 24.

The authors selected 67 problems, including previously solved ones. Many can be expressed as extrema of a score over feasible constructions. Continuous or infinite-dimensional spaces sometimes require discretization. Success on a restricted search space usually gives a one-sided bound for the original question. Even the direction of that bound depends on what is optimized.

**Circle packing.** Fit n disjoint open disks inside a unit square, maximizing the sum of radii. If a feasible packing scores S, the optimum is at least S. A failed search for anything better cannot establish an upper bound. The paper describes refinements after publishing rounded constructions. Coordinates, precision and the feasibility check are part of the evidence.

An independent upper bound follows from the total area. Since π times the sum of squared radii is at most one, Cauchy–Schwarz gives

    (sum of radii)² ≤ n × sum of squared radii ≤ n / π.

This bound can be loose. A score close to a loose bound and a proof of optimality are different achievements.

**What we implemented.** Our [local experiment](../experiments/packing/plan.md) searches coordinates with a fixed numerical proposal routine and optimizes the radii at those coordinates. It studies how retained state affects search. AlphaEvolve can change the search program itself. The experiment therefore cannot validate or invalidate the paper's claims about LLM program evolution.
