# Field guide · What should the next attempt do?

[Overview](README.md) · [Evidence index](sources.md) · [Worked experiments](experiments/README.md)

This is a set of proposed operating procedures drawn from the studies. The thresholds are starting points for local measurement. No paper tests this entire recipe.

## Start with an acceptance contract

Before opening a second context, write down the task in a form that can reject a superficially good answer.

```text
Goal and domain
What must remain unchanged
Smallest known example or counterexample
Evidence visible to the generator
Independent evidence reserved for acceptance
Budget for proposals, checks, elapsed time and human review
Who can change the specification
When to return unresolved
```

If an assumption controls which answer is correct, resolve it first. For example, “count the odds below n” and “count the odds up to and including n” differ on every positive odd input. No amount of sampling resolves a genuine ambiguity about intent.

## Diagnose the bottleneck

| Observation | Next move | Evidence to collect |
| --- | --- | --- |
| A precise diagnostic identifies one local error | Repair once and replay prior checks | Which failures disappeared or reappeared? |
| Two revisions repeat the same assumption | Try an independent derivation without showing it the failed approach | Are the first substantive steps different? |
| Every candidate fails at the same missing definition | Look up the accessible library or API version | Was the needed definition in context? |
| Plausible candidates disagree | Construct a small input on which they give different outputs | Which expected result follows from the contract? |
| Many public passes fail independent review | Audit the tests, reference or theorem statement | Can a deliberately broken example pass? |
| The right answer often exists but loses selection | Replay a different selector on saved candidates | How large is the [selection gap](studies/02-search.md)? |
| The task has a score and many feasible solutions | Keep several incumbents and log scores over budget | Do independent lineages catch up later? |
| Tools succeed but people spend longer | Time review, cleanup and handoffs | Does total human effort fall at matched quality? |

## Playbook A · A disputed mathematical claim

1. Restate quantifiers, domains and boundary cases. Separate the supplied claim from any conjecture you are allowed to modify.
2. Search small cases or degenerate configurations. Preserve a counterexample with enough information for someone else to verify it.
3. If the claim survives, try two proof routes with different intermediate goals. Check the most fragile lemma before expanding the whole argument.
4. Ask a reviewer to locate the first unjustified implication. Supply an explicit “no error found” option to avoid forcing a criticism.
5. If formalizing, check the top-level statement against examples and human intent. Record the Lean and library versions, compile the complete file and inspect the target with `#print axioms`. Review any added axioms and admitted proofs.
6. Return the status precisely. A numerical pattern, counterexample, informal proof and checked theorem support different conclusions.

**Reusable instruction**

> Preserve the original statement verbatim. Identify its most fragile assumption. Try to falsify it independently. If it survives, propose two different intermediate lemmas and explain which remaining obligations each would discharge. Mark any unproved steps.

[Evidence on retrieval and proof plans](papers/formal.md) · [Evidence on answer and step disagreement](papers/verification.md)

## Playbook B · A coding issue with an existing suite

1. Pin the base revision. Write a minimal reproduction and verify that it fails for the intended reason. Record passing tests that protect existing behavior.
2. Retrieve the relevant symbol, its callers and a nearby test. Keep unrelated logs behind file references.
3. Try a minimal edit. Run the reproducer and regressions. If the trace identifies a local fault, repair it. If the contract is unclear, surface the disputed behavior.
4. If candidates remain tied, derive a discriminating input from the contract. An independent enumerator or a slower, simpler reference is often useful.
5. Review the smallest surviving diff. Check for weakened tests, unrequested API changes and changes to the evaluator. Recheck against reserved cases in a clean environment.
6. Report commands, outcomes, untested behavior and review time. If all candidates fail, retain the reproducer for the next attempt.

**Reusable instruction**

> Produce the smallest failing example on the original revision. Show what should happen, how you know, and what actually happens. Keep a separate list of behaviors that must continue to work. After the fix, rerun both sets and report remaining uncertainty.

[Evidence on patch selection](papers/software.md) · [Evidence on tool feedback](papers/feedback.md)

## Playbook C · Discover a construction

1. Define the feasible set, objective and direction of improvement. Decide which side of a bound a witness establishes.
2. Build an independent checker for the proposed object. Test it on an intentionally invalid object and on a known feasible baseline.
3. Choose what the model edits. A witness, a generator and a scoring function are different artifacts. Protect the acceptance checker.
4. Keep the same evaluation budget for repeated fresh starts, a single incumbent and a population. Save the best witness at fixed checkpoints and count failed proposals.
5. Re-evaluate a promising generator on unseen seeds. Export the exact object and replay its certificate. State any approximation, discretization and remaining gap.

**Reusable instruction**

> Separate search from certification. Return the candidate object in machine-readable form, its objective value, an independent feasibility check, and the strongest inequality justified by the object. Identify what an optimality proof would still need.

[Evidence on evolutionary search](papers/evolution.md) · [Local experiment](experiments/packing/plan.md)

## Handoff for longer investigations

```text
Base revision and toolchain
Current target and forbidden changes
Verified fact — evidence pointer — assumptions
Candidate explanation — what would disprove it
Failed approach — smallest reproducible failure
Next discriminating action — remaining budget
```

Share a checked consequence only at the scope where its assumptions hold. A theorem proved with an additional hypothesis or a test that passes only on a private branch carries that dependency. Recheck stale evidence after changing the underlying revision.

## How to read a result table

- **Unit.** A completion, an entire agent run, a timed proof search or a human task?
- **Budget.** What happened inside one attempt? Include verifier calls, retries, candidates, parallel work, training and difficulty estimation.
- **Information.** Did the model receive correct files, an answer key, hidden tests or human stopping decisions?
- **Selection.** Could a deployed user identify the reported success? A pass@k metric can count a success that no available selector would choose.
- **Denominator.** All assigned tasks, parseable answers, selected failures or tasks expressible in a formal language?
- **Uncertainty.** How many independent problems or people? Were the same tasks paired? What was excluded?
- **Transfer.** Which model, task distribution and environment produced the result? What would break if those changed?

## When an individual decision may be challenged

Before accepting a result, record which claim the checker establishes and which source could contradict it. In a document task compare required sources with planned sources, planned sources with fetched versions, and claims with the fetched evidence. Mark inaccessible or unknown records explicitly.

For any exception, record the authority that accepted it and how the decision can be corrected. Check the minimum evidence required while respecting confidentiality. A signature records accountability. Evaluate detection accuracy separately.

See the [Unified v3 comparison](connections/unified-v3.md) and [32-case exercise](connections/case-audit.md).
