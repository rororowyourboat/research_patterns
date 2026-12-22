# 07 · Recursive decomposition

[Previous study](06-formalization.md) · [Next study](08-retrieval.md) · [Paper notes](../papers/formal.md)

**Question.** Can a partial success be reused without carrying the entire failed attempt?

## A proof dependency graph

The [staircase result](04-experimentation.md) can be divided into three facts.

| Fact | Inputs | Result |
| --- | --- | --- |
| A | Natural n | There are k = floor((n+1)/2) odd rows |
| B | Natural k | The first k odd lengths sum to k² |
| C | A and B plus row ordering | The odd rows among 1 through n contain k² cells |

A and B can proceed independently. C also needs the bridge that the selected rows really are the first k odd lengths. A graph can hide this obligation if an edge records only a name. Write down the exact proposition and how it will be instantiated.

If B is proved under an extra assumption k > 0, C now needs a separate empty case. Keep the dependency visible. A high count of completed lemmas can coexist with a blocked theorem.

## Coding counterpart

Separate parsing a report, counting qualifying rows and rendering the total. The parser promises rows in the supplied order. The counter assumes consecutive one-based indices. These do not compose unless the caller supplies a guarantee or the counter validates the indices. An integration test with skipped rows detects the gap even when each component passes its own tests.

## How much to split

When a valid route is too hard, isolate a smaller obligation with a cheap check. When an obligation is false, replace the plan. When the missing result already exists, [retrieve it](08-retrieval.md). Splitting a false statement into more subtasks consumes budget without making the original argument true.

**Comparison to test.** Freeze a library revision and compare whole-task solving, a fixed human decomposition and a revisable model-generated decomposition. Keep total model and checker budgets equal. Report root success, reused checked facts and integration failures. Treat a conditional lemma as complete only with its conditions recorded.
