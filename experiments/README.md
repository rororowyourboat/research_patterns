# Four ways to study selection

[Study 02](../studies/02-search.md) · [Paper on process supervision](../papers/verification.md) · [Packing experiment](packing/plan.md)

Run commands from the repository root. The first two programs need only Python 3.12 and the standard library. They never execute downloaded code.

## 1. Replay real math candidates

**Question.** Does a selector that picks more exact answer strings also pick more solutions that reviewers accept?

We reanalyzed the public [PRM800K repository](https://github.com/openai/prm800k) using the [phase 2 test annotations](https://github.com/openai/prm800k/blob/main/prm800k/data/phase2_test.jsonl). This is our own descriptive analysis of a selected annotation file. The separate large scored sample bank used in Figure 3 of the paper is outside this analysis.

```sh
curl -fL https://media.githubusercontent.com/media/openai/prm800k/main/prm800k/data/phase2_test.jsonl -o /tmp/phase2_test.jsonl
python experiments/prm_audit.py /tmp/phase2_test.jsonl
```

The script verifies the file digest against the Git LFS pointer. The raw data stay outside the repository.

### Two different labels

The file has 2,762 rows. Group by problem text, full pre-generated steps and final answer. This leaves 2,715 proposals on 458 distinct problem strings. For duplicate annotations we retain a decisive label over a give-up, reject conflicting decisive labels, and average duplicate scores. No decisive conflicts occurred. The raw rows include 103 exact matches flagged with an error, falling to 101 after grouping.

| Human finish reason | Exact answer string | Different answer string |
| --- | ---: | ---: |
| Solution | 403 | 180 |
| Found error | 101 | 1,936 |
| Gave up | 9 | 86 |

Of the 504 exact matches with a decisive annotation, 101 (20.0%) have a flagged step. That fraction describes these selected examples. The dataset construction sought convincing wrong solutions, and labelers can make mistakes. It is unsuitable for estimating the error rate of ordinary model use.

Two examples explain why the distinction matters. Line numbers are one-based in the pinned file.

- **Line 1369.** A proposed count of two-digit primes with digit sum eight ends at three. The reasoning includes 89, whose digits sum to 17, and rejects 53. The correct set is 17, 53 and 71. The count survives two compensating mistakes.
- **Line 2703.** A reviewer flags the opening step of a continuity argument. Under the usual real-variable interpretation, equating the two affine expressions at the breakpoint is justified by the one-sided limits. The notation uses n, and the annotation alone does not explain the objection. Flagged steps deserve review before treating them as mathematical refutations.

### Replaying three selectors

Each problem receives equal weight. Uniform gives equal probability to each unique proposal. Plurality keeps candidates with the most frequent literal answer. Verifier keeps those with the highest supplied pre-generated verifier score. Ties share probability equally among surviving candidates. The scores were already present in the dataset. We did not train or run a verifier.

| Policy | Human solution label | If all selected unknowns count as solutions | Exact string match |
| --- | ---: | ---: | ---: |
| Uniform | 21.89% | 25.38% | 19.25% |
| Plurality | 30.09% | 33.68% | 28.03% |
| Verifier | 32.10% | 35.15% | 25.11% |
| Any candidate in bank | 58.30% | — | 53.71% |

The bottom row is two separate ceilings. It asks whether a choice satisfying each criterion existed. The verifier misses 26.20 percentage points of available human-labeled coverage. Some of this gap may reflect noisy labels. A selector cannot recover a valid proof on a task where no candidate provides one.

**Sensitivity.** We resampled 458 problem groups with replacement 10,000 times, keeping each problem's two policies paired. The verifier minus plurality difference was +2.01 percentage points for solution labels (95% percentile interval −1.14 to +5.23) and −2.92 points for literal matches (−6.22 to +0.23). Both intervals include zero. These describe variation under resampling this bank. They do not correct selection bias, related problems or annotation errors.

Literal equality misses equivalent expressions. The original project's grader uses additional normalization and symbolic checks. Plurality here also uses literal strings, so it shares a representation with one evaluation criterion. Before attributing a reversal to verification quality, repeat with domain-aware equivalence and independent review of disagreements.

### What if we normalize the answers?

Run `python experiments/notation.py /tmp/phase2_test.jsonl` on the same file. This sensitivity check strips outer whitespace and paired math delimiters, and represents simple integers, finite decimals and integer fractions as exact rationals. It preserves units, variable names, order and unsupported expressions. It never evaluates model-provided code. These rules are deliberately limited and can be inappropriate for tasks that ask for a specific representation.

Holding the selected candidates fixed, the rules recover 50 additional answer matches. For instance, `.35625` and `0.35625` now agree. The ceiling on reference matches moves from 53.71% to 58.52%. Grading with those rules increases the literal vote's answer score to 30.50% and the verifier's to 27.51%.

Using normalized forms for voting as well moves its human solution rate from 30.09% to 30.15%. The verifier minus plurality difference on human labels becomes +1.95 points (paired interval −1.19 to +5.18). The disagreement in point estimates survives this limited check. It remains uncertain, and a full mathematical equivalence judgment is still missing.

## 2. Exhaust a small synthetic patch bank

```sh
python experiments/selection.py
```

For the [odd-count task](../studies/01-repair.md), draw with replacement from seven handwritten slots. Three use floor division, two use the correct formula, one special-cases n = 3, and one adds one unconditionally to floor division. Enumerate every ordered set of draws, including all 16,807 outcomes at N = 5. The selector votes by patch identity among survivors, breaks ties by first appearance and abstains if none survives.

| Five draws | Correct on independent cases | Wrong | Abstained |
| --- | ---: | ---: | ---: |
| Vote | 28.04% | 71.96% | 0.00% |
| Filter on 0, 2, 4 | 30.95% | 69.04% | 0.01% |
| Also require 3 | 65.40% | 28.51% | 6.09% |
| Also require 1 | 81.41% | 0.00% | 18.59% |

The audit uses inputs 5 through 31. Coverage rises from 28.57% with one draw to 81.41% with five, yet plain voting falls slightly. The most common patch has a systematic bug. A test at 3 eliminates floor division but leaves a special case. A second odd example eliminates that shortcut. Zero errors here only covers this constructed bank and audit.

**Try changing the assumption.** Replace one floor slot with another correct slot, then rerun. Keep the audit inputs fixed. What happens to coverage and the plurality winner? Which result depends on the generator, and which depends on the acceptance rule?

## 3. Compare search policies on a mathematical construction

[Circle packing study](packing/README.md) compares fresh proposals, one incumbent, four chains and an elite archive under a fixed evaluation budget. The proposal generator is numerical. The output is a geometric witness we can check with integer arithmetic.

## 4. Challenge an evidence-completeness check

Run `python experiments/attestation.py`. The [Unified v3 case](../connections/case-audit.md) compares documentary evidence that looks identical downstream despite two different upstream failures. The exercise enumerates five binary fault switches. All facts and checks are synthetic.

## Checks

Run `python -B -m unittest discover -s experiments` from the root. The tests require no downloaded data. For the packing results use the separate [certificate audit](packing/README.md).
