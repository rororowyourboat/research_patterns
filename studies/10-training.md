# 10 · Learning from verifiable rewards

[Previous study](09-memory.md) · [Paper notes](../papers/training.md) · [Overview](../README.md)

**Question.** Which behavior should improve across tasks after training?

A search policy can solve today's problem with many attempts. Training may make later attempts cheaper. Those outcomes have different measures. Fix the inference budget before comparing trained models.

## Match signal to behavior

| Desired behavior | Possible training signal | Failure hidden by that signal |
| --- | --- | --- |
| Produce a formal proof | Proof checks against a fixed target | Incorrect formalization of intent |
| Preserve a right answer while correcting a wrong one | Reward progress between attempts | A policy that damages its first attempt to earn recovery credit |
| Produce a familiar patch | Text similarity to a merged change | Alternative correct repairs or nearly identical bugs |
| Repair observed behavior | Tests on a fixed environment | Overfitting visible examples |

For a group of proof attempts where none pass, a binary checker is informative to a human but gives no ordering within that group. Smaller reachable subgoals can help. For code, a continuous text signal may rank many wrong edits while failing to recognize a valid alternative. Include independent behavioral evaluation.

## A decision before changing weights

Replay an archive of failures. Mark which had a good solution already present, which lacked context and which lacked a viable proposal. Improve selection or retrieval first if either explains most failures. For residual failures, test a trained revision policy against extra sampling at equal deployment cost.

**Report both axes.** A policy with expensive training and cheaper inference may pay off only across many repeated tasks. If training costs T and saves c per successful future task at equal quality, break-even occurs after T/c tasks for positive c. Include evaluation, data preparation and retraining costs. If c is nonpositive, this particular cost argument does not justify training.

Keep untouched tasks split by project or dependency family and measure first-attempt success, final success, regressions, checker calls and human minutes. Compare with [SCoRe's transition counts](../papers/feedback.md) and [SWE-RL's reward ablation](../papers/training.md).
