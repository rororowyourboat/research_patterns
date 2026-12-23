# When feedback changes the next model

[Formal search](formal.md) · [Software repair](software.md)

A runtime verifier selects today's answer. A training reward changes the distribution of answers generated later. Reusing a convenient runtime score as the training objective can expose its shortcuts at scale.

## DeepSeek-Prover-V2 · Checked binary rewards

[Paper, v2](https://arxiv.org/pdf/2504.21801v2) · training section, paragraphs on expert iteration and reinforcement learning.

Expert iteration filters generated proofs through Lean and learns from successful attempts. In the later reinforcement learning stage the authors sample groups of 32 proofs for each of 256 theorems per iteration. A verified proof earns one, otherwise zero. A group-relative update compares the candidates for the same statement. If every attempt fails or every attempt succeeds, binary rewards provide no within-group ordering.

The authors curate challenging but reachable prompts. Turning subgoals into tasks is a way to obtain positive examples on the way to a more difficult goal. It also changes the training distribution. Check performance on unseen complete problems, especially where the decomposition itself is the hardest part.

**Operational implication.** Before launching training, histogram the fraction of successful attempts per prompt. Inspect all-zero groups for broken specifications, environment mismatches and tasks beyond current reach. Inspect all-one groups for triviality and leakage.

## SWE-RL · Continuous rewards from historical patches

[Paper, v2](https://arxiv.org/pdf/2502.18449v2) · §§2–3, Tables 1–2 and Figure 5.

Given an issue and code context, the model produces an edit. Malformed output receives −1. A valid patch receives a similarity score between zero and one from Python's SequenceMatcher against the historical merged patch. This provides a training signal without rebuilding every repository. Two equally valid implementations can differ greatly in text.

| Comparison | Condition | Reported repair score |
| --- | --- | ---: |
| Supervised fine-tuning | Correct files supplied, greedy repair | 29.6% |
| RL with exact patch match | Correct files supplied, greedy repair | 29.0% |
| RL with continuous similarity | Correct files supplied, greedy repair | 34.8% |
| Supervised fine-tuning | Full Agentless Mini pipeline | 36.2% |
| RL with continuous similarity | Full Agentless Mini pipeline | 41.0% |

The continuous-versus-exact comparison in Figure 5 changes the reward among RL runs. Both use historical text. This contrasts sparse and denser supervision without testing whether a behavioral reward would do better. The complete pipeline adds search and validation. Subtracting 34.8 from 41.0 would mix several changes, including how files are located.

**A failure case to test.** Given a historical patch that changes `x > 0` to `x >= 0`, a near-copy retaining the original operator can score highly yet fail on zero. An alternative implementation using a different helper may be correct but score poorly. Keep behavioral tests independent from the reward and deliberately include different valid implementations.

## Decision before training

Use a frozen task set to compare three low-cost options first. Can better retrieval supply missing facts? Can a better selector recover candidates already present? Can a clearer specification fix evaluator disagreement? If all three fail and the same error recurs across tasks, a training intervention becomes easier to motivate. Keep a separate evaluation split by project or dependency family.
