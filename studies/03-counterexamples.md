# 03 · Counterexample-guided synthesis

[Previous study](02-search.md) · [Next study](04-experimentation.md) · [Overview](../README.md)

**Question.** What must a revision remember for a failed attempt to guarantee progress?

## The original mechanism

Solar-Lezama et al., [Combinatorial Sketching for Finite Programs](https://people.csail.mit.edu/asolar/papers/asplos06-final.pdf), Figure 4, §5.4 and Table 1, use two solvers. A programmer supplies a partial implementation with unknown choices. One solver finds choices consistent with the examples so far. The other searches the finite input domain symbolically for a violation. A violation becomes a permanent constraint.

The logic is “there exists a choice of program such that for every input the specification holds.” The search alternates between finding that choice and trying to refute it. If no choice fits even the examples, expand or revise the program template after checking the specification. If the verifier times out, return unknown.

For a finite input domain and exact terminating solvers, every returned counterexample must be new because the candidate already satisfies the previous ones. This guarantees termination. For a finite candidate class, each valid counterexample removes at least the failed candidate. An LLM that merely reads old failures can repeat them. Enforce the constraints outside the model.

**Cost caveat.** Table 1 reports four iterations for the 15-bit polynomial case and 24 for the 32-bit parity case. The former spends 97.93 seconds in verification while the latter spends 3.12. Iteration counts hide the relative costs of proposing and checking. These are historical solver measurements.

## A finite experiment you can replay

Synthesize the number of positive odd integers up to n on 0 through 31. A human provides the family floor((a × n + b) / d). We enumerate 60 programs, including multiple encodings with equivalent behavior. The reference explicitly counts odd numbers.

```python
from itertools import product

def reference(n):
    return sum(i % 2 for i in range(1, n + 1))

def value(candidate, n):
    a, b, d = candidate
    return (a * n + b) // d

family = list(product(range(4), range(5), range(1, 4)))
examples = []
while family:
    proposal = family[0]
    failure = next((n for n in range(32)
                    if value(proposal, n) != reference(n)), None)
    if failure is None:
        break
    assert failure not in examples
    examples.append(failure)
    family = [c for c in family if value(c, failure) == reference(failure)]
assert family and proposal == (1, 1, 2)
assert all(value(proposal, n) == reference(n) for n in range(32))
print(examples, proposal)
```

The verifier uses exhaustive enumeration in place of SAT. The procedure finds a program on a finite specification. The [parity proof](01-repair.md) is what extends this particular result to all natural numbers.

## Compare the workflows

- **Repair** can use an error message to guide an edit. It may forget an older failure.
- **Best-of-N** chooses among an already generated bank. It can use a new test to rank that bank without generating anything.
- **Counterexample-guided synthesis** uses every failure to change which future candidates are admissible. It can still use repair or sampling inside the proposal step.

For software, a failing input needs an expected behavior or invariant. A random crash alone is only useful if the input is legal and the contract excludes that crash. For mathematics, a single counterexample refutes a universal conjecture, but the next conjecture is a different claim. Get permission before weakening a fixed requirement.

**Next experiment.** Compare returning the smallest failing input with returning an input that eliminates the most remaining candidates. Count evaluation work spent selecting the example. A more informative witness may cost more than a few additional iterations.
