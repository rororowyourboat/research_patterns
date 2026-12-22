# When does a second attempt help?

[Repair study](../studies/01-repair.md) · [Search allocation](allocation.md)

A correction loop has two separate jobs. **Detection** decides whether to reopen a candidate. **Revision** proposes a better one. A system can be good at revision and still lose accuracy by reopening correct solutions. Two papers help separate the effects.

## Huang et al. · Large Language Models Cannot Self-Correct Reasoning Yet

[Paper, v2](https://arxiv.org/pdf/2310.01798v2) · Tables 2–3 and 7. Read the experiment setup before interpreting the title.

The authors compare two stopping policies. In the oracle condition, the evaluator knows the ground truth and protects an already-correct response from further revision. In the intrinsic condition, the model generates an answer, critiques it, and revises without this signal. Each additional full round costs two calls.

| GPT-4 on GSM8K | Accuracy | Difference from initial |
| --- | ---: | ---: |
| Initial answer | 95.5% | — |
| Correction with oracle stopping | 97.5% | +2.0 pp |
| Intrinsic, one round | 91.5% | −4.0 pp |
| Intrinsic, two rounds | 89.0% | −6.5 pp |

These are 200 sampled questions for the historical GPT-4 setup. At baseline there are only nine errors to fix and 191 correct answers to damage. If we fixed all nine but broke ten, accuracy would still fall. This is a sensitivity example. The aggregate table alone cannot reconstruct individual transitions.

**A second control matters.** Table 7 compares debate against spending the same number of generated responses on independent sampling and voting. At six responses on GSM8K the authors report 83.2% for debate against 85.3% for self-consistency. At nine the corresponding values are 83.0% and 88.2%. Response counts leave context length and latency uncontrolled.

**What travels.** Keep a record of which signal triggered revision. A human who silently picks only bad outputs to send back supplies valuable information. Report that intervention. Model versions, prompts and sampling settings limit attempts to generalize these numbers to current systems.

## Chen et al. · Teaching Large Language Models to Self-Debug

[Paper, v2](https://arxiv.org/pdf/2304.05128v2) · §4.3, experimental setup, Tables 2c and 3b.

The MBPP setting has 500 Python tasks. One of three tests appears in the prompt, and two remain hidden. The authors vary what information the model gets during debugging, including a condition where it has to infer behavior without execution. They cap debugging at ten turns.

| GPT-4 on MBPP | Accuracy |
| --- | ---: |
| Baseline | 72.8% |
| Simple feedback without execution | 76.0% |
| Simple feedback with execution | 78.8% |
| Unit-test feedback | 80.6% |
| Unit-test feedback plus explanation | 80.4% |
| Unit-test feedback plus trace | 80.2% |

The largest displayed change from baseline is 7.8 percentage points. The difference between simple feedback with and without execution is 2.8 points. These answer different questions. Attributing the entire 7.8 points to execution would also credit it for extra attempts and changed feedback.

**A useful negative result.** The longer explanation and trace formats do not beat plain unit-test feedback in this column. The tiny gaps do not establish that explanations hurt. Look at Table 2b before choosing one universal format. On TransCoder the GPT-4 unit-test row is 88.8% and adding explanations reaches 90.4%.

**Transfer to a repository.** Preserve the smallest failure that distinguishes the current behavior from the contract. Record input, expected value, observed value, and the source of the expectation. Expose a trace only when it resolves a remaining ambiguity. Two hidden examples are still a weak proxy for deployment behavior.

## A decision rule to test

Let p be initial accuracy, f the fraction of initially wrong answers fixed, and b the fraction of initially right answers broken. Count unchanged outputs, including skipped revisions. For one policy applied to a fixed cohort,

    final accuracy − initial accuracy = (1 − p) f − p b

This is a counting identity. At p = 0.95, repairing 40% of the errors permits a break rate below about 2.1% for a net win. At p = 0.50 the same fix rate permits almost 40%. A policy can change sign when deployed on easier tasks.

Log the four transitions right→right, right→wrong, wrong→right and wrong→wrong using an independent evaluator. Where a class is absent, mark its conditional rate undefined. Compare both end-to-end gain and the cost per additional solved task.

### What would change our recommendation?

On matched tasks, compare a fresh answer, a critique-only revision and a revision with a concrete failure. Blind the final grader to policy. If failure details add no gain once call budgets and initial candidates are shared, the extra attempt may explain the result. If right→wrong dominates, tighten the trigger before adding another round.

## A counterpoint from training · SCoRe

[Training Language Models to Self-Correct via Reinforcement Learning, v2](https://arxiv.org/pdf/2409.12917v2) · §§5–6, Tables 2–3.

A negative result for prompting a fixed model leaves a different question open. Can a model learn when to revise? The first training stage optimizes the second attempt while constraining the distribution of the first attempt to stay near the base model. The second stage trains both turns and rewards improvement. During evaluation the second prompt gives no correctness label.

| MATH500 | First correct | Fixed | Broken | Second correct |
| --- | ---: | ---: | ---: | ---: |
| Base | 52.6% | 4.6% | 15.8% | 41.4% |
| SCoRe | 60.0% | 5.8% | 1.4% | 64.4% |

Here fixed and broken are shares of **all** problems. In the equation above they correspond to (1 − p) f and p b. For the base model, 23 repairs lose to 79 regressions on 500 problems. For SCoRe, 29 repairs exceed seven regressions. The largest change between those transition counts is the drop in broken answers. The initial answers also differ, so these are not matched corrections of identical drafts.

On HumanEval the trained system moves from 52.4% to 64.6%, with 15.2 points gained and 3.0 lost. The code model was trained on MBPP using execution rewards. The math model used answer matching. The authors used different Gemini models across domains.

**Reconciliation.** Huang et al. ask what an existing model does after prompting. SCoRe changes the model using labeled rewards before asking it to correct without feedback. The second result cannot be obtained simply by copying its evaluation prompt. To compare revision skills directly, also ask both models to correct the same bank of frozen first attempts.
