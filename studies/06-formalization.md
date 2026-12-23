# 06 · Informal reasoning and formal verification

[Paper notes](../papers/formal.md) · [Next study](07-decomposition.md) · [Overview](../README.md)

**Question.** What does a checker's success actually certify?

An informal plan can contain several translations. The real-world goal becomes a mathematical statement. That statement becomes a formal expression. A proof is then searched for in an environment with definitions and axioms. Verification is strongest at the last boundary.

## The same proof can certify the wrong interface

Suppose the intended contract counts positive odd integers strictly below n. A correct proof of the inclusive formula from [study 01](01-repair.md) still yields the wrong contract. Use n = 1 before launching proof search. The desired count is zero while the inclusive formula gives one.

| Layer | Math review | Software review |
| --- | --- | --- |
| Intent | Are endpoints, domains and quantifiers right? | Are caller expectations and failure behavior captured? |
| Encoding | Does the formal definition denote that set? | Are integer types, preconditions and indexing conventions right? |
| Derivation | Does every dependency check? | Do verification conditions hold for the implementation? |
| Integration | Are axioms and imports acceptable? | Do wrappers, runtime and dependencies satisfy the assumptions? |

## A round trip to try

Hand the formal statement alone to a second reader. Ask them to paraphrase it and compute boundary outputs without seeing the desired formula. Compare against examples chosen from the user's description. Disagreement is cheaper to resolve before proof search.

In Lean, a file that elaborates with an admitted proof is incomplete. Check the final theorem's dependencies with `#print axioms`, inspect warnings and review the assumptions. A formal proof of a conditional claim may still leave the condition open.

## Comparison

[Process supervision](../papers/verification.md) can prioritize candidates for further work. Lean checks a constructed proof relative to a formal environment. A possible workflow combines them by ranking partial plans cheaply and checking every accepted proof formally. Check the translation independently in both cases.

**Experiment.** Seed a set of formal statements with endpoint, quantifier and domain mistakes. Compare direct proof attempts with independent paraphrase and boundary probes before search. Count wrong statements discovered, valid ones rejected and time spent before first useful feedback. This is a proposed experiment. We did not run Lean.
