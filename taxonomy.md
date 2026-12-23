# A working taxonomy

[Research overview](README.md) · [First study](studies/01-repair.md)

Classify a particular run or stage. A system may explore conjectures in one stage, search for proofs in another and train on successful traces later. Giving the entire system one label hides these transitions.

## 1. Describe the problem before choosing a workflow

| Dimension | Questions to record | Why it changes the design |
| --- | --- | --- |
| Objective | Find a witness, prove a universal claim, optimize a score, explain a result or discover a question? | One witness establishes existence. Optimality also needs a bound. |
| Specification | Is the goal precise, incomplete, disputed or evolving? | An ambiguous requirement can survive thousands of passing tests. |
| Representation | Is a candidate a proof sketch, tactic, patch, program, test or construction? | The representation determines what tools can inspect and modify. |
| Evaluation | How reliable, informative, independent and expensive is feedback? | A precise local error supports repair. A noisy score may require repeated trials. |
| Dependencies | Can branches proceed independently? Can partial results be checked in isolation? | Shared assumptions and changing interfaces raise coordination costs. |
| Knowledge | Which definitions, libraries, data and prior decisions are needed? | Missing context can look like a reasoning failure. |
| Resources | How much elapsed time, compute, context and expert attention are available? | Parallelism may reduce latency while increasing total cost. |
| Consequences | What is the cost of a false acceptance or false rejection? Can we undo the action? | High-impact decisions may need an independent final review. |

## 2. Describe the workflow

Use one or more values per axis. Record unknowns explicitly.

| Axis | Typical values |
| --- | --- |
| Control | Human steering, fixed pipeline, model chooses actions, hybrid |
| Search | Single attempt, sequential repair, independent samples, branching tree, evolving population |
| Feedback | Human critique, model critique, diagnostic, counterexample, scalar score, proof obligation |
| Retained state | Latest attempt, failure set, dependency graph, archive, retrieved documents, learned weights |
| Coordination | Single worker, independent workers, shared workspace, planner and workers |
| Learning | Within one attempt, across attempts, across sessions, parameter updates |
| Acceptance | Human review, test suite, exhaustive finite check, checked proof, threshold against a baseline |

### Example classification

| Axis | Repair a Lean proof | Repair a Python function |
| --- | --- | --- |
| Control and search | Fixed loop, sequential edits | Fixed loop, sequential edits |
| Feedback | Remaining goals and elaboration errors | Failing inputs and expected outputs |
| Retained state | Current proof and imported lemmas | Current patch and regression tests |
| Coordination and learning | One worker, within session | One worker, within session |
| Acceptance | Kernel checks the stated theorem under reviewed assumptions | Tests pass and reviewer checks the contract |

Both use the same search policy. The evidence for acceptance differs. This is why we record search and acceptance separately.

## 3. Audit the checker

- An LSP carries information between developer tools and a language server. Diagnostics depend on the underlying analyzer.
- A successful build establishes the enabled compilation checks. A test suite exercises selected behaviors.
- A concrete counterexample can refute a universal claim. Failing to find one leaves the claim open unless coverage is exhaustive for the specified domain.
- Lean's kernel checks a proof term against a formal statement. Review the translation, imported assumptions and any admitted results such as `sorry`.
- A human grader can assess relevance, clarity and intent. Record the rubric and disagreements when judgments vary.

Feedback used to guide search can become a target for overfitting. Where possible, reserve an independent acceptance check and record when its results were revealed.

## 4. Choose the next experiment

| Observation | First comparison to try |
| --- | --- |
| Failures point to small, distinct mistakes | Repair versus fresh attempts |
| Attempts repeat the same mistaken assumption | Diverse approaches versus more samples of one approach |
| A fix reintroduces an earlier bug | Latest diagnostic versus accumulated counterexamples |
| Candidates pass visible checks and fail review | Strengthen the specification or independent evaluation before increasing search |
| A promising partial result gets rediscovered | Explicitly stored lemmas or artifacts versus fresh context |
| Experts spend more time reviewing than solving | Compare total human minutes with and without assistance |

These are hypotheses for choosing experiments. Record the outcome even when the suggested intervention loses.

## 5. Decide what the workflow must be able to defend

[Unified v3](connections/unified-v3.md) adds an institutional question. Even if the output is correct, can a reviewer establish why this particular decision was permissible? Record the decision and its audience before choosing what to retain.

| Dimension | Ask separately |
| --- | --- |
| Consequences | How serious, reversible and widely distributed are the effects of an error? |
| Reconstruction duty | Who may challenge this decision? What evidence do they need and for how long? |
| Intent | Is the goal ambiguous, or are there many valid ways to achieve a clear goal? |
| Scope | What independent evidence could reveal a source class absent from the plan? |
| Authority | Who can prevent release, approve an exception or correct a previous decision? |

A proof certificate may let us check a result without storing every search branch. A decision affecting a particular person may additionally require traceable sources and a correction process. The [worked case](connections/case-audit.md) illustrates how a verifier can be internally consistent while sharing the generator's blind spot.
