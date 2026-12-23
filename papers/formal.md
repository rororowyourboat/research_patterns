# Three ways to make a proof search easier

[Study sequence](../README.md) · [Training signals](training.md) · [Process supervision](verification.md)

A search can fail because it cannot find an existing lemma, because it needs a new intermediate statement, or because every attempted proof is too difficult to supply a training signal. Different papers intervene at each point.

## Yang et al. · LeanDojo and ReProver

[Paper, v2](https://arxiv.org/pdf/2306.15626v2) · §§4–6, Tables 1–2, Appendix C.1.

**Where is the right lemma?** LeanDojo exposes states, tactic execution and dependency information. ReProver retrieves relevant premises accessible at the current declaration, then supplies them to a tactic generator. Retrieval training uses difficult negatives from the same file. These distinguish nearby but unhelpful lemmas from a truly useful one.

| Measurement | Random split | Novel premises split |
| --- | ---: | ---: |
| Retriever recall@10, accessible premises | 38.4% | 27.6% |
| Recall@10, all premises | 36.2% | 23.1% |
| Recall@10, without in-file negatives | 33.1% | 25.7% |
| Prover pass@1 with retrieval | 51.2% | 26.3% |
| Prover pass@1 without retrieval | 47.6% | 23.2% |

The novel split requires a test proof to use a premise unused in training proofs. That premise can still be available in the environment. The split tests generalization to less familiar dependencies. The 24.9-point difference between full-model scores across splits is descriptive. The underlying tasks changed. Within each split the retrieval comparison is much smaller, +3.6 and +3.1 points.

**Budget trap.** Pass@1 allows one ten-minute best-first proof search, with 64 candidate tactics per expansion. The generator can consider many tactics in that single attempt. Recall@10 measures retrieval separately. The prover can use a larger retrieved context.

**Programming transfer.** Restrict the candidate API set to the dependency version, imports and visibility of the current file. Add a test split requiring unfamiliar functions. Measure both whether the relevant definition was found and whether the final patch succeeded. This separates retrieval misses from misuse of a retrieved definition.

## Harmonic · Aristotle

[Technical report](https://arxiv.org/pdf/2510.01346) · §§2.1.2, 2.1.7, 2.2 and 3.1.

**Which lemma should exist?** An informal solver sketches a proof, restructures it into short lemmas, formalizes the statements, and uses Lean errors to correct them. Formal search attempts the lemmas and target. The next pass receives a list marked proved or unproved. It can keep proved results and either subdivide a stubborn step or change the route entirely.

Inside formal search, multiple actions can lead to the same state. The system identifies equivalent states using goals, local context expressions and variable names. This permits graph search and reuse. The report describes a caveat involving tactics that use global state. A cache keyed only by the printed goal can silently confuse different contexts.

The report describes five solved problems out of six from IMO 2025. Humans translated the original statements. The system also used parallel sketches, repeated corrections, test-time training and a specialist geometry system. These outcomes cannot isolate the contribution of a single component or establish performance under a contestant's resource budget.

**Practice.** Keep the top-level theorem immutable during proof attempts. Store checked lemmas with their imports, assumptions and toolchain revision. If a branch stalls, ask two separate questions. Is the intermediate statement actually true? If so, what smaller fact would make the remaining step routine? A timeout answers neither.

## DeepSeek-Prover-V2

[Paper, v2](https://arxiv.org/pdf/2504.21801v2) · Figure 3, training section and Tables 1–2.

**Can decomposition create training examples?** The authors turn intermediate goals into stand-alone theorems, sometimes supplying earlier subgoals as premises. Expert iteration collects verified successes. This can produce useful examples even when the original theorem is still beyond the prover. A subgoal proved under extra assumptions remains conditional until those assumptions are discharged.

The same 671B model in the reasoning mode reports the following miniF2F-test results.

| Attempt budget k | Reported pass@k |
| ---: | ---: |
| 1 | 61.9% ± 1.6% |
| 32 | 82.4% ± 0.6% |
| 1,024 | 86.6% ± 0.3% |
| 8,192 | 88.9% (217/244) |

The first expansion adds 20.5 points while moving from 1,024 to 8,192 adds 2.3. Cost per additional solve matters. A large supply of checked proofs makes large-k search operationally useful when the formal target is right. A high score alone says nothing about whether the theorem captures the user's intended claim.

## A small comparison to run

For a fixed library revision and a set of theorems, compare four arms with the same time and token limits. Give the baseline only the local state, then add retrieval, proposed lemmas, or both. Log elaboration failures separately from search timeouts. Count the original theorem as solved only after all dependencies check and a reviewer accepts the statement. Report how much verification time and prompt space each mechanism consumes.
