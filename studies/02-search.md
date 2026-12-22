# 02 · Parallel search and best-of-N

[Overview](../README.md) · [Previous study](01-repair.md) · [Paper notes](../papers/allocation.md) · [Runnable exercise](../experiments/README.md)

**Question.** If a good answer is already somewhere in the sample, why might the system still fail?

**Status.** Worked comparison and literature synthesis.

## Three distinct quantities

Generate N answers independently of one another's text, then freeze the bank. They can be generated serially if time allows. Independence of context and simultaneous execution are different decisions.

1. **Coverage** asks whether at least one candidate is correct. Observed coverage over banks gives an oracle upper bound for selectors restricted to those candidates.
2. **Selection accuracy** asks whether the returned candidate is correct according to a separate grader. Count abstentions as unsolved and report them.
3. **Selection gap** is coverage minus selection accuracy. On a fixed bank, this many percentage points are available to a better selector.

With identical independent draws at a fixed per-task success probability p, coverage is 1 − (1 − p)^N. The formula fails if samples copy one another. Even with independent draws within a task, averaging p first can badly overstate coverage. If half the tasks always succeed and half always fail, average p is 0.5 and actual coverage stays at 50% for every N.

## Mathematics · A vote can discard a proof

Return to counting positive odd integers up to and including n. For n = 9, suppose five paths report 4, 4, 4, 5 and 5. A plurality returns 4. A path listing 1, 3, 5, 7, 9 provides a checkable witness for this input. Counting those entries and checking completeness selects 5. Neither the vote nor this example proves the universal formula. That takes a separate argument such as the [parity proof](01-repair.md).

If the task instead requests a proof of a fixed theorem, all compliant candidates already agree on the target. Vote counts for the final statement carry no information. Route candidates through proof checking or review the first unsupported inference.

## Programming · Rank the patches after testing them

Suppose three patches implement floor division and two implement ceiling division. Existing tests on even inputs let all five pass. A test for n = 3 separates them. Before generating more patches, ask which test would distinguish the survivors.

The [Agentless ablation](../papers/software.md) compares several filters on one repair pipeline. The [exercise](../experiments/README.md) lets us inspect every decision on a miniature bank with a misleading edge case.

## Where it differs from repair

| Decision | Sequential repair | Independent proposals |
| --- | --- | --- |
| Information passed forward | Candidate and feedback | Shared original task |
| What may go wrong | An early mistake anchors the chain | Repeated assumptions create a wrong plurality |
| Useful evidence | Fixes and regressions per step | Coverage and selection gap at each N |
| Human leverage | Diagnose the first false premise | Separate valid alternatives with a discriminating test |

A hybrid keeps multiple starts and revises promising candidates. [Snell et al.](../papers/allocation.md) found settings where this beat either extreme. Their revision model and difficulty estimates matter for transfer.

## Experiment design

For each task compare an eight-step chain, eight starts and four two-step chains. Freeze model, original context, total token cap, checker-call cap, stopping policy and final rubric. Retain intermediate candidates, including those discarded. Evaluate each bank under the same selector. Separately replay alternative selectors on one bank.

Record paired per-task outcomes, invalid generations, estimated cost, elapsed time and reviewer minutes. Stratify using information available before the run. If coverage rises while selection stays flat, test a better discriminator. If coverage stays low, inspect whether all starts used the same mistaken decomposition.
