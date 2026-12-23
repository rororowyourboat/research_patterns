# 04 · Computing before proving

[Previous study](03-counterexamples.md) · [Evolutionary search](../papers/evolution.md) · [Overview](../README.md)

**Question.** When an example suggests a new claim, what would count as independent confirmation?

## Paper case · Code-based self-verification

Zhou et al., [Solving Challenging Math Word Problems Using GPT-4 Code Interpreter with Code-Based Self-Verification](https://arxiv.org/pdf/2308.07921v1), Tables 1 and 4, ask a tool-using model to check an answer using code. Their ensemble also weights votes using the model's reported verification state.

| MATH condition | Reported accuracy |
| --- | ---: |
| GPT4-Code | 69.69% |
| Natural-language verification | 69.29% |
| Code-based verification | 73.54% |
| Code-based verification and weighted voting, 16 paths | 84.32% |

The first three rows are the useful comparison for feedback type. The last row combines another selection policy with more samples. A self-written program may repeat the same modeling error as the derivation. Code execution only establishes what that program computed.

## A worked discovery path

For each positive integer n, form a staircase with row lengths 1 through n. Count the cells in odd-numbered rows. Enumeration gives 1, 1, 4, 4, 9, 9, 16, 16. Pairing adjacent terms suggests the square of the number of odd rows.

```python
def enumerate_cells(n):
    return sum(1 for row in range(1, n + 1) if row % 2
               for col in range(row))

assert [enumerate_cells(n) for n in range(1, 9)] == [1, 1, 4, 4, 9, 9, 16, 16]
assert all(enumerate_cells(n) == ((n + 1) // 2) ** 2 for n in range(101))
```

**Independent argument.** Let k be the number of odd rows. The j-th such row contains 2j − 1 cells. That is the difference between j² and (j − 1)², so the sum telescopes to k². A program that returns the closed form is now justified for every natural n under exact integer arithmetic. The first eight values motivated the conjecture. They could also fit a formula with an extra term that vanished only on those eight inputs.

**Programming analogue.** Keep the slow enumerator as a small-input reference. Check the optimized formula on zero, parity changes and large inputs near the target language's integer limits. The proof over natural numbers leaves overflow behavior open.

## Transfer test

Ask one solver for a formula, another for a structurally different checker, and a reviewer for an input where both might fail under a shared assumption. Compare against the same solver writing both artifacts. Count common-mode mistakes and cost per corrected answer. This test concerns independence of representations, not just the number of agents.
