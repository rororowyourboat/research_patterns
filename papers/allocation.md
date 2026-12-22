# How should we spend another generation?

[Parallel search study](../studies/02-search.md) · [Feedback](feedback.md)

## Wang et al. · Self-Consistency Improves Chain of Thought Reasoning in Language Models

[Paper, v4](https://arxiv.org/pdf/2203.11171v4) · Table 1, §3.2 and Table 6.

Sample several independent completions for one prompt. Extract the final answer from each, group equivalent answers, and return the group with the largest count. Different derivations can contribute to the same group. This approximates summing probability mass over paths that reach a given answer.

**Read Table 1 across aggregation rules.** For PaLM-540B on GSM8K, greedy decoding scores 56.5%, an unweighted vote 74.4%, and a normalized weighted sum 74.1%. The unnormalized weighted sum scores 59.9%. The experiments report 40 sampled outputs per run and ten runs for self-consistency. The comparison with greedy decoding changes both compute and policy. The comparison among aggregation rules highlights the effect of how paths are scored.

**Why this can work.** If many routes end at 12 and wrong answers scatter across 5, 7 and 9, even a minority of correct samples can win a plurality. If the prompt repeatedly elicits the same unit error, the modal answer can be wrong. A larger sample then makes the wrong decision more stable.

**What to implement.** Specify an equivalence rule before looking at results. Convert fractions to exact rational values where appropriate, keep units and domain restrictions, log parsing failures, and set a tie rule. For programs, compare behavior on discriminating inputs. Agreement on those inputs defines a provisional group. For proofs, a shared conclusion says little about the derivations.

## Snell et al. · Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters

[Paper, v1](https://arxiv.org/pdf/2408.03314v1) · §§3–6, Figures 3, 5, 7–8 and Appendix M.

The authors vary two decisions on MATH. One changes how the next candidate is produced, conditioning on prior attempts or starting fresh. The other changes how learned verifiers guide search or select answers. Their sequential model was fine-tuned for revisions. Merely appending “try again” to a general chat prompt is a different treatment.

**Figure 7.** Hold the generation budget at 128 and vary the allocation between independent starts and revisions. The easier bins favor sequential revision. Harder bins have an interior optimum combining both. In this experiment, difficulty is relative to a particular model. A textbook label like “advanced” is an unreliable substitute.

**Figure 8.** Adaptive allocations can outperform a parallel baseline in an example using 64 versus 256 samples. Inspect the accounting before making a cost claim. Oracle difficulty bins use pass rates estimated from 2,048 samples per question. The paper also studies predicted difficulty from verifier scores. It chooses strategies by two-fold cross-validation and explicitly excludes the cost of estimating difficulty. Four times fewer generated samples in this comparison does not imply a fourfold reduction in a user's bill.

**Figure 3 and Appendix M.** Stronger optimization against a learned step scorer can expose its weaknesses. The authors describe repetitive low-information steps and very short solutions. Beam search's advantage at small budgets can disappear as the budget increases. A useful diagnostic is a rising internal score paired with flat or declining independent accuracy.

## Compare the mechanisms

Voting estimates which answer appears most often. Verifier selection asks which candidate best meets a scoring rule. Revision changes the distribution of candidates. Each can be varied separately.

Try a two-stage evaluation. First replay different selectors on the very same bank of outputs. Then freeze one selector and change how that bank is produced. Keep the final grader hidden throughout. This separates gains from better candidates and gains from better selection.

A practical hypothesis for an eight-proposal budget is to compare eight fresh starts, four starts with one revision each, and one chain of eight. Charge for any routing signal. If a proposed adaptive policy has to solve the question to estimate difficulty, compare it to just submitting that solution.
