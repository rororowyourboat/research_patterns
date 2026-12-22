# 01 · Generate, verify, repair

[Study sequence](../README.md) · [Taxonomy](../taxonomy.md)

**Question.** When does feedback make editing a candidate more useful than starting over?

**Status.** Worked example and proposed experiment. The traces below are illustrative. They do not measure model performance.

## Mechanism

Keep one candidate. Run a check, give the candidate and diagnostic to the model, and request a revision. End on acceptance, budget exhaustion or repeated failure without progress. Save the last candidate and unresolved obligations when stopping.

This is sequential search with one worker and a fixed controller. Its main assumption is that the diagnostic says something useful about how to improve the current attempt.

## One task, two kinds of evidence

Count the odd integers in the inclusive interval from 1 to a natural number n. The count is zero at n = 0.

### Mathematics

Suppose the proposed formula is floor(n / 2). At n = 3 the odd integers are 1 and 3, so the count is 2 while the formula gives 1. The proposed statement is false. Revising a proof of it cannot help.

If the goal is to discover the formula, we can revise the conjecture to floor((n + 1) / 2). To prove it, split by parity.

- For n = 2k there are k pairs (1, 2), …, (2k − 1, 2k), each with one odd member. The formula gives k, including the empty case.
- For n = 2k + 1 there are k such pairs and one additional odd member. The formula gives k + 1.

This is an informal proof. A Lean study would also need a precise definition of the count and a checked proof connecting it to the formula. If the original theorem was supplied as a fixed requirement, report the counterexample and request a decision before changing it.

### Programming

Assume Python integers with n ≥ 0. The first implementation returns `n // 2`. It passes inputs 0, 2 and 4. An independent reference implementation exposes the missing case.

```python
def reference(n):
    return sum(i % 2 for i in range(1, n + 1))

def count_odds(n):
    return (n + 1) // 2

assert 3 // 2 != reference(3)
assert all(count_odds(n) == reference(n) for n in range(101))
```

The repair preserves the contract and changes the implementation. The test establishes agreement on 101 inputs. The parity argument explains why the formula works beyond them. Porting to fixed-width integers would introduce a new obligation because n + 1 could overflow.

## What changes between patterns?

| Policy | What the next attempt receives | Failure to watch for |
| --- | --- | --- |
| Repair | Previous candidate and latest failure | An early design mistake persists |
| Best-of-N | Original task and a fresh context | All attempts repeat the same shortcut |
| Counterexample-guided synthesis | Constraints from all prior counterexamples | The verifier misses part of the intended domain |

These policies can overlap. Keeping n = 3 as a regression test makes this repair retain a counterexample. A full synthesis loop would actively seek a violating input for each candidate and enforce all accumulated constraints.

## Proposed comparison for study 02

Use a set of paired counting tasks with varied endpoints and parity conditions. Freeze the task statements, model version, tools and final evaluation before sampling.

1. Give each policy up to four proposals per task with the same total token and checker-call limits. Use the same initial attempt for both.
2. Let repair see the latest candidate and public diagnostic. Let fresh attempts see only the original task. Use the first public pass in either arm, or record failure if none passes.
3. Evaluate the selected answer once on reserved cases for code and a blinded proof rubric for informal math. Record changes to the task statement as failures.
4. Report paired success counts, public passes rejected by the final check, total tokens, wall time and human review minutes. Keep math and code results separate.

**Prediction.** Repair will help most when the failure isolates a small error. Fresh attempts may win when the first approach relies on a false premise. Inspect losing cases to see whether that explanation holds.

**Related reading.** [Agentless and Aristotle](../sources.md) illustrate different ways to structure validation. Neither result isolates the causal effect of this particular repair policy.

## Further reading and measurement

[Feedback evidence](../papers/feedback.md) compares oracle stopping, intrinsic critique, executable feedback and trained revision. [Study 02](02-search.md) changes the next attempt from a revision to a fresh candidate. The [local exercise](../experiments/README.md) isolates selection on a fixed bank. It does not run the proposed four-attempt model comparison above.
