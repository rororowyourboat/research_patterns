# 08 · Retrieval and context selection

[Previous study](07-decomposition.md) · [Next study](09-memory.md) · [Paper notes](../papers/formal.md)

**Question.** Is a failure due to missing knowledge or to misuse of available knowledge?

## Separate four failure modes

1. The relevant definition does not exist at the pinned revision.
2. It exists but is inaccessible from this file or proof context.
3. It is accessible but never reaches the model's input.
4. It is visible but the candidate uses it incorrectly.

Each calls for a different intervention. A longer prompt helps only some of them.

## Paired retrieval exercise

For the staircase proof, ask for a result about summing an arithmetic progression. A lemma about a sum starting at zero may require reindexing. Record its actual statement, the required domain and how the boundary k = 0 behaves. Prefer evidence from the current library over a name recalled from another version.

In code, look for an existing odd-count utility. A helper named `count_odds` might count values in a supplied list, handle a half-open range or use one-based indexing. Read its signature, one call site and one boundary test before substituting it.

## Diagnostic trial

Run the task once with ordinary search and once with a reviewer supplying the needed declaration. The second is an oracle diagnostic. Measure it separately from deployed performance. If even the supplied fact fails to help, inspect how it is applied. If the gap is large, improve indexing, scope filtering or ranking.

Track retrieval recall among known useful facts, prompt size and final success. Annotate alternative valid routes so a new proof using different premises is not counted as a reasoning failure. Compare the [LeanDojo split](../papers/formal.md) with the [SWE-agent interface ablation](../papers/coordination.md). Availability and presentation both matter.
