# 05 · Evolutionary search

[Previous study](04-experimentation.md) · [Next study](06-formalization.md) · [Papers](../papers/evolution.md) · [Experiment](../experiments/packing/README.md)

**Question.** Does the search improve when a strong candidate can displace other branches?

## From restarts to a population

Start with four feasible disk packings. Alter a center, recompute feasible radii and score the resulting configuration. There are several ways to decide which configuration gets another chance.

- In four independent chains a child competes with its own parent. A weak lineage survives until its own descendants improve.
- In an elite archive a child competes with all four incumbents. Several close relatives may crowd out different starting points.
- A diversity-preserving archive could maintain groups with different structural properties, such as the number of disks touching a wall. That would require choosing and measuring a useful feature.

The [local comparison](../experiments/packing/plan.md) tests the first two against fresh starts and one greedy chain. The third is a proposed extension. Merely storing four candidates does not guarantee diversity.

## What changes in program search?

For a scheduling problem, a candidate might be a single schedule or a program that constructs schedules. An accepted schedule can be checked for feasibility on today's jobs. A reusable scheduling rule needs evaluation across different job mixes. Separate hard constraints such as deadlines from soft preferences such as average waiting time.

Keep the evaluator stable during comparisons. If it changes, replay archived candidates or retire their old scores. Otherwise the archive compares incompatible measurements.

## Compare to adjacent patterns

Independent sampling produces a bank without inheritance. Revision preserves one lineage. Evolution adds selection across lineages and a policy for choosing parents. Training can change the proposal distribution between tasks even if the archive is empty. These mechanisms can be combined.

**Next experiment.** Log parent IDs and the number of distinct surviving initial lineages. Compare an elite archive with an archive that caps descendants per lineage. A late loss in score alone cannot show that diversity collapsed.
