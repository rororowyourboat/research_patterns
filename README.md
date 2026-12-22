# Research patterns in AI-assisted mathematics and programming

**When should we spend the next minute repairing an answer, trying a different approach, improving the checker, or asking a human?**

This repository studies how people, models and tools solve problems together. We compare workflows across mathematics and programming, starting with a common hypothesis. A human sets the goal, a model proposes a solution, and a tool supplies feedback until the solution passes.

That describes a useful loop. It leaves three questions open. Who decides what counts as success? How does a failed attempt change the next one? What survives after the session ends?

## Start here

1. [Map the problem](taxonomy.md) by its constraints and the evidence needed to accept a result.
2. [Study generate, verify, repair](studies/01-repair.md) through a shared math and coding example.
3. [Check the evidence](sources.md) for what real systems achieved and what remains uncertain.
4. [Use the study template](studies/template.md) to compare the next pattern with an existing one.

## What we've learned so far

- **Formal checking is one route to strong results.** [Gemini Deep Think and Aristotle](sources.md#mathematical-reasoning) both reported gold-level performance on 2025 IMO problems. One produced natural-language proofs for human graders. The other combined informal reasoning, Lean proof search and a geometry solver. The headline score alone tells us little about the assurance each workflow provides.
- **The model can write the search procedure.** [AlphaEvolve](sources.md#discovery) evolved programs that find mathematical constructions. This lets a single proposal generate many candidates. A better construction can improve a bound while leaving optimality open.
- **An agent can follow a fixed workflow.** [Agentless](sources.md#software-engineering) localized bugs, produced patches and validated them in a prescribed sequence. The choice of who controls the next step is separate from the choice of how many candidates to try.
- **Measure the human work too.** [Developer studies](sources.md#human-effort) show why benchmark solves, review time and end-to-end productivity deserve separate measurements.

## Study sequence

Each row names a mechanism. A single system can use several. The order puts close comparisons together so each study can change one decision at a time.

| Study | Pattern | Question that distinguishes it | Status |
| --- | --- | --- | --- |
| 01 | [Generate, verify, repair](studies/01-repair.md) | Can a diagnostic improve the current candidate? | Worked example |
| 02 | Parallel search and best-of-N | When does a fresh attempt beat another repair? | Next |
| 03 | Counterexample-guided search | What changes when every discovered failure becomes a constraint? | Planned |
| 04 | Computational experimentation | Can examples help us choose the claim itself? | Planned |
| 05 | Evolutionary search | When should we preserve a population of programs? | Planned |
| 06 | Informal reasoning and formal verification | Where should we translate an idea into a checkable statement? | Planned |
| 07 | Recursive decomposition | Which subresults can be verified and reused independently? | Planned |
| 08 | Retrieval and context selection | Which existing facts should be available at each step? | Planned |
| 09 | Persistent memory and asynchronous work | What must survive a handoff between workers or sessions? | Planned |
| 10 | Reinforcement learning with verifiable rewards | When should feedback change future model behavior through training? | Planned |

## How we compare

For each pattern, trace one mathematical task and one programming task, identify the closest alternative, and propose a comparison under a fixed budget. Record failures and human interventions alongside successful outputs. Distinguish **reported findings**, **worked examples**, **hypotheses** and **measured replications**. This repository currently contains a literature synthesis and an illustrative study. No benchmark results have been reproduced here.
