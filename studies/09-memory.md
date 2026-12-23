# 09 · Persistent memory and asynchronous work

[Previous study](08-retrieval.md) · [Next study](10-training.md) · [Evidence](../papers/coordination.md)

**Question.** What can two workers safely reuse after exploring different branches?

## Give each artifact a scope

| Artifact | Useful scope | Revalidate when |
| --- | --- | --- |
| Proved lemma | Statement, hypotheses, imports, toolchain | Definitions, hypotheses or dependencies change |
| Counterexample | Domain, input, disputed claim | The target claim changes |
| Reproducer | Base revision, dependencies, expected behavior | The contract or fixture changes |
| Failed strategy | Specific conditions, tools and budget | Any blocking condition changes |
| Diagnosis | Hypothesis with a test | New evidence contradicts it |

A failed proof branch may introduce an auxiliary point P. A derived fact about the original triangle may transfer to another branch only if it follows from the original assumptions. A coding branch may introduce a helper. Its test may be reusable on the base branch only if it exercises the original public interface.

## A lightweight protocol

Freeze a shared target and base revision. Give workers independent questions. For each handoff record prerequisites, a replayable artifact and the smallest remaining uncertainty. A coordinator rechecks the shared artifact on the common base. Keep rejected candidates when they explain a failure, but mark them as rejected.

**Example handoff.** On the inclusive odd-count task, n = 3 returns 1 instead of 2 on the base revision. Inputs 0, 2 and 4 still pass. The suspicion is endpoint handling. Test n = 1 independently to detect a special case at 3. The observed outputs are stronger evidence than the diagnosis.

## Compare against a fresh context

Give new workers the same task with no memory, a transcript or a short record containing checked artifacts. Measure repeated mistakes, stale assumptions, reading time, successful completion and total compute. Include tasks where a prior assumption deliberately changes. An effective memory system must know when to stop reusing a fact.
