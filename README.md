# Research patterns in AI-assisted mathematics and programming

**When should we spend the next minute repairing an answer, trying a different approach, improving the checker, or asking a human?**

This repository studies how people, models and tools solve problems together. We compare workflows across mathematics and programming, starting with a common hypothesis. A human sets the goal, a model proposes a solution, and a tool supplies feedback until the solution passes.

That describes a useful loop. It leaves three questions open. Who decides what counts as success? How does a failed attempt change the next one? What survives after the session ends?

## What must survive a successful search?

The [comparison with Unified v3](connections/unified-v3.md) connects this research to epistemic engineering. A correct answer, a checkable artifact and a defensible decision can require different evidence. In the [missing-document exercise](connections/case-audit.md), two histories produce the same memo. Only an independently sourced record reveals whether the plan itself was incomplete. See the [academic connections](connections/assurance-literature.md) and [proposed validation studies](connections/validation.md).

## Start here

- **Considering AI at your firm?** Use the [adoption guide](adopting-ai.md) to identify checkable tasks, budget review capacity and design a pilot.
- **Using these ideas today?** Open the [field guide](field-guide.md) for math, coding and discovery workflows, prompts and stopping rules.
- **Studying the papers?** Start with the [evidence index](sources.md). Each reading note points to specific tables, describes the intervention and explains what the evidence leaves unresolved.
- **Testing a workflow?** Try the [experiments](experiments/README.md), including a replay of 2,715 distinct annotated math proposals from 458 problems and a fixed-bank coding exercise.
- **Designing a system?** Classify the task and the workflow separately using the [taxonomy](taxonomy.md).

## Four findings that changed our approach

1. **Count regressions as well as repairs.** In [SCoRe's MATH500 comparison](papers/feedback.md), the base model fixed 23 answers and broke 79. The trained model fixed 29 and broke seven. Preserving good answers accounts for much of the difference in second-turn behavior.
2. **Measure whether you can select a success.** In [our PRM800K audit](experiments/README.md), 58.30% of problem groups contained a human-labeled solution. Picking by the supplied verifier score selected one 32.10% of the time. This is a selected annotation bank with noisy labels. It illustrates a diagnostic, not a general model accuracy estimate.
3. **Test the behavior that must change.** On SWE-bench Lite, [Agentless](papers/software.md) went from 77 resolved issues with voting to 81 with regressions and 96 after adding reproduction tests. Existing tests and a bug reproduction answer different questions.
4. **Compare search policies at the budget you will use.** In [288 numerical packing runs](experiments/packing/README.md), an elite archive beat four independent chains on 65 of 72 paired cases at 64 evaluations. At 8,192 evaluations it won 34 of 72. These counts pool three different sizes for orientation. The study reports each separately.

## How the systems differ

- **Formal checking is one route to strong results.** [Gemini Deep Think and Aristotle](sources.md#mathematical-reasoning) both reported gold-level performance on 2025 IMO problems. One produced natural-language proofs for human graders. The other combined informal reasoning, Lean proof search and a geometry solver. The headline score alone tells us little about the assurance each workflow provides.
- **The model can write the search procedure.** [AlphaEvolve](sources.md#discovery) evolved programs that find mathematical constructions. This lets a single proposal generate many candidates. A better construction can improve a bound while leaving optimality open.
- **An agent can follow a fixed workflow.** [Agentless](sources.md#software-engineering) localized bugs, produced patches and validated them in a prescribed sequence. The choice of who controls the next step is separate from the choice of how many candidates to try.
- **Measure the human work too.** [Developer studies](sources.md#human-effort) show why benchmark solves, review time and end-to-end productivity deserve separate measurements.

## Study sequence

Each row names a mechanism. A single system can use several. The order puts close comparisons together so each study can change one decision at a time.

| Study | Pattern | Question that distinguishes it | Status |
| --- | --- | --- | --- |
| 01 | [Generate, verify, repair](studies/01-repair.md) | Can a diagnostic improve the current candidate? | Worked example |
| 02 | [Parallel search and best-of-N](studies/02-search.md) | When does a fresh attempt beat another repair? | Worked comparison |
| 03 | [Counterexample-guided search](studies/03-counterexamples.md) | What changes when every discovered failure becomes a constraint? | Executable example |
| 04 | [Computational experimentation](studies/04-experimentation.md) | Can examples help us choose the claim itself? | Executable example |
| 05 | [Evolutionary search](studies/05-evolution.md) | When should we preserve a population of programs? | Local experiment |
| 06 | [Informal reasoning and formal verification](studies/06-formalization.md) | Where should we translate an idea into a checkable statement? | Study design |
| 07 | [Recursive decomposition](studies/07-decomposition.md) | Which subresults can be verified and reused independently? | Worked example |
| 08 | [Retrieval and context selection](studies/08-retrieval.md) | Which existing facts should be available at each step? | Diagnostic exercise |
| 09 | [Persistent memory and asynchronous work](studies/09-memory.md) | What must survive a handoff between workers or sessions? | Handoff protocol |
| 10 | [Reinforcement learning with verifiable rewards](studies/10-training.md) | When should feedback change future model behavior through training? | Study design |

## How we compare

For each pattern, trace one mathematical task and one programming task, identify the closest alternative, and propose a comparison under a fixed budget. Record failures and human interventions alongside successful outputs. Distinguish **reported findings**, **worked examples**, **hypotheses** and **measured replications**. Use the [study template](studies/template.md) for additions. Our experiments cover a selected public annotation bank, a synthetic patch bank, numerical search and simulated evidence omissions. They do not reproduce the original model training or benchmark runs.
