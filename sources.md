# Evidence notes

[Research overview](README.md)

These notes summarize author reports. Scores from different protocols should be read in their original settings.

## Reading paths

| Decision | Papers and comparison | Start with |
| --- | --- | --- |
| Revise or preserve the current answer? | [Huang, Self-Debugging and SCoRe](papers/feedback.md) | Oracle stopping, execution and learned correction |
| How to allocate generation budget? | [Self-consistency and test-time compute](papers/allocation.md) | Vote, verifier or mixed search |
| Can an answer conceal a reasoning error? | [Let's Verify Step by Step](papers/verification.md) | Figure 3 and the [annotation audit](experiments/README.md) |
| How to turn a failure into a constraint? | [Combinatorial Sketching](studies/03-counterexamples.md) | A finite solver and its termination conditions |
| Can computation check a derivation? | [Code-based self-verification](studies/04-experimentation.md) | Compare prompts before adding votes |
| Where do Lean systems spend effort? | [LeanDojo, Aristotle and DeepSeek-Prover-V2](papers/formal.md) | Retrieval, lemma generation and subgoal curricula |
| Does better patch selection save time? | [Agentless, EvalPlus and METR](papers/software.md) | Patch, evaluation suite and human task as distinct units |
| Which state should survive? | [SWE-agent, Reflexion, AlphaGeometry2, scaling agents and Darwin Gödel Machine](papers/coordination.md) | Interface, reflection, facts, coordination and software changes |
| What should evolve? | [AlphaEvolve and Mathematical Exploration and Discovery at Scale](papers/evolution.md) | Witnesses versus programs that discover them |
| What should be rewarded? | [DeepSeek-Prover-V2 and SWE-RL](papers/training.md) | Checked proofs versus patch similarity |

These are targeted readings of primary papers, with versions linked where available. They were chosen for contrasts in mechanisms, accessible methods and interpretable comparisons. This is a selective review, with historical model versions and heterogeneous budgets. The following shorter entries provide additional context.

## Mathematical reasoning

- [Gemini Deep Think at IMO 2025](https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/) describes parallel exploration and natural-language proofs graded by IMO coordinators. The system scored 35/42. The report does not isolate the effect of parallel thinking.
- [Aristotle](https://arxiv.org/abs/2510.01346) reports gold-equivalent performance on the 2025 problems using Lean proof search, informal lemma generation and a specialized geometry solver. Comparing the two systems requires accounting for time, translation and evaluation procedures.

## Discovery

- [AlphaEvolve technical report](https://arxiv.org/abs/2506.13131) describes an evolutionary program search that found a procedure for multiplying two 4 × 4 complex matrices with 48 scalar multiplications. This operation count alone does not establish a wall-clock speedup.
- [AlphaEvolve mathematical study](https://arxiv.org/abs/2511.02864) reports rediscovering best known solutions on most of 67 selected problems and improving several. The selection favors questions with useful computational evaluators.

## Software engineering

- [Agentless](https://arxiv.org/abs/2407.01489) reported 96 resolved issues out of 300 on SWE-bench Lite using localization, repair and validation. The paper also documents issues with benchmark descriptions. Treat this as a historical demonstration of a fixed pipeline.
- [SWE-RL](https://arxiv.org/abs/2502.18449) reported 41% on SWE-bench Verified after training with a reward based on similarity to historical patches. Patch similarity is a proxy for correctness. This is a different benchmark from Lite.

## Coordination

- [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) compared 260 configurations across six benchmarks. Coordination helped some decomposable tasks and hurt some sequential ones. Applying that finding to proof search or repository maintenance is a hypothesis to test.

## Human effort

- [METR randomized study](https://arxiv.org/abs/2507.09089) covered 16 experienced developers and 246 tasks in familiar repositories. Allowing early-2025 tools increased completion time by 19% in this setting.
- [METR follow-up, February 2026](https://metr.org/blog/2026-02-24-uplift-update/) discusses later signs of speedup, participant selection and difficulty measuring concurrent work. The authors describe the new estimate as unreliable. Neither study supplies a universal productivity multiplier.

## Assurance and governance

The [Unified v3 literature review](connections/assurance-literature.md) connects these studies to measurement validity, interface design, assurance cases, contestability and incident analysis. The [crosswalk](connections/unified-v3.md) distinguishes points of agreement from hypotheses and tensions.
