# When a verifier scores the reasoning

[Local audit](../experiments/README.md) · [Formal proof systems](formal.md) · [Sampling](allocation.md)

## Lightman et al. · Let's Verify Step by Step

[Paper, v1](https://arxiv.org/pdf/2305.20050v1) · §§2–4, Figure 3, Appendix F Table 4. [Data and labeling protocol](https://github.com/openai/prm800k).

### Three levels of evaluation

1. **Supervision.** A process reward model (PRM) receives labels for intermediate steps. An outcome reward model (ORM) receives judgments about complete solutions. Stopping annotation at the first error focuses attention on where the solution first fails.
2. **Selection.** The generator produces multiple solutions. A reward model scores them and a selector returns one. A high score remains a prediction.
3. **Reporting.** The main evaluation measures whether the selected final answer is correct. This can reward a correct endpoint reached through invalid reasoning.

These levels are easy to conflate. A process-supervised model can select a final answer more accurately without establishing the correctness of each argument.

### Read the experiment

Figure 3 compares selection from up to 1,860 candidates per problem on a held-out 500-problem MATH subset. At the largest budget, process supervision gives 78.2% solved, outcome supervision 72.4% and voting 69.6%. These are best-of-many results. One model response is a different unit.

The authors used different training data for the large runs. The outcome model saw 100 uniform samples per training problem. The process dataset used active learning that deliberately sought convincing mistakes. The comparison describes two training pipelines. A more controlled study needs to match data, label budget and generator. The paper's smaller-scale experiments tackle parts of this question.

### How step scores become a solution score

Appendix F varies how to treat neutral labels and how to combine step scores. Counting neutral as positive and multiplying gives 78.2%. Taking the minimum gives 77.6%. When neutral counts as negative, product gives 77.4% and minimum 77.8%. The ordering changes across label conventions.

If each step receives 0.98, a product gives about 0.904 for five steps and 0.668 for twenty. The minimum stays at 0.98. Product penalizes length, while minimum lets repeated moderate risks go uncounted. Neither score is automatically a calibrated probability of proof validity.

### What to borrow

- Ask a reviewer to isolate the first unsupported inference, state the missing condition and mark uncertainty. Later deductions may inherit the same error.
- Reserve review time for confident failures, especially cases where a cheap final-answer check and a process reviewer disagree.
- Compare outcome, process and vote selection on identical candidate banks. Track both final-answer and reasoning judgments.
- Maintain a random audit slice. A review queue enriched for hard negatives is helpful for training but misleading as an estimate of prevalence.

### Evidence we checked ourselves

Our [annotation audit](../experiments/README.md) found a two-digit-prime example with the right count and the wrong set. It also found a questionable error annotation. Human labels, literal answer comparisons and mathematical validity are three different signals. The phase-two annotations and the full Figure 3 scored bank serve different roles and their numbers should not be pooled.
