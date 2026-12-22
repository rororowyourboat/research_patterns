# How to test the open claims in Unified v3

[Source claims, §12](https://github.com/rororowyourboat/practical_ai_catalogue/blob/9ef0b426df0e99f53d67bafcba200e71506f5ea9/unified%20v3#L590-L624) · [Academic connections](assurance-literature.md) · [Synthetic case](case-audit.md)

These are proposed studies. Only the toy handoff checks have been run. A research program can test whether the framework helps practitioners before attempting to establish a general causal theory.

## 1. Start with a diagnostic comparison

**Prediction.** Splitting source selection from retrieval improves diagnosis when the same visible symptom can arise from either one.

Create paired, fictional tasks with independently known requirements. Inject a source omission, retrieval miss, unsupported conclusion, output-format failure or no fault. Include combinations and cases with insufficient evidence to distinguish causes. Keep the incident key hidden.

Cross two factors so the contribution of terminology can be distinguished from the contribution of instrumentation.

| | Final artifact and retrieved evidence | Also provide confirmed intent, plan and independent register |
| --- | --- | --- |
| Ordinary review checklist | A | B |
| FCTAF-guided review | C | D |

Randomize cases across reviewers and conditions. Prevent a reviewer from seeing both versions of the same incident. Fix the time budget. Ask for symptom, earliest supported cause, other possible causes, missing evidence, proposed intervention and confidence. Permit “insufficient information.” Score whether the intervention actually fixes the case in replay.

- **Primary outcome** is proportion of successful repairs without new failures. Compare D with B to estimate the incremental value of the framework given equivalent evidence.
- **Secondary outcomes** include diagnostic time, correct abstentions, unnecessary escalations, false localization on clean cases and reviewer agreement. Estimate uncertainty by case family and reviewer, accounting for repeated observations.
- **Interpretation.** If B and D improve equally over A and C, the main benefit may come from preserving independent evidence. If D improves on B, the framework adds something beyond logging. If C elicits confident guesses on indistinguishable cases, strengthen its abstention rule.

Use separate training cases to refine definitions. Freeze the rubric, primary contrast and sample-size plan before the held-out evaluation. A small pilot should estimate variance and usability. It cannot establish production prevalence.

## 2. Test predictions at the right level

| Claim | Comparison | Evidence against the strong reading |
| --- | --- | --- |
| Capability–inspectability tradeoff | Same tasks and foundation model, vary stage visibility and feedback independently. Measure task success and blinded reconstruction at matched budgets. | Repeated simultaneous improvement rules out a universal inverse relationship. A tradeoff on the efficient frontier could remain. |
| Three signals locate a regime boundary | Code individuation, scrutiny and reversibility before observing independently documented review obligations. Compare continuous, threshold and domain-specific models on held-out institutions. | A smooth model predicts equally well, or the inferred cutoff moves substantially across settings. |
| Drift toward less attestation | Compare required and actual checks at each release. Track changed mandates, workloads, bypasses, independent replacements and recoveries. | No net erosion or changes largely explained by changed obligations. |
| Friction interacts with depth | Cross clean versus incomplete sources with short versus long dependency paths, holding task family constant. | The effect is additive on the preregistered scale or the interaction reverses across task families. |
| Stages I–II dominate failures | Sample successes, incidents, abandoned tasks and near misses. Label symptoms and initiating defects separately. Adjudicate uncertain cases by replay. | Later failures dominate after adjusting for unequal detection, or raters cannot reliably classify causes. |
| Suitability verdict predicts project viability | Have raters apply v3 to pre-build documents without seeing outcomes. Compare with a simple risk and cost checklist. | V3 adds no predictive or decision value relative to the simpler baseline. |

**Avoid circular tests.** If scrutiny is defined as a reconstruction obligation, predicting that obligation from scrutiny largely repeats the definition. Use independently coded inputs and a distinct outcome such as successful reconstruction under challenge. “Must be defensible” is a normative constraint. “These signals predict failed reconstructions” is an empirical claim.

## 3. Measure drift without treating every change as degradation

For each decision type keep the versioned requirement, applicable claims, evidence sources, checks, responsible role and override policy. Sample completed cases and ask an independent reviewer to reconstruct the decision. Count required claims supported by valid evidence and unresolved exceptions. Report missing high-consequence claims separately so a good average cannot conceal them.

A falling number of checkpoints can coexist with better coverage if a new check subsumes several weak ones. Conversely, a stable count can hide loss of independence when a verifier starts reading the planner's own manifest. Measure what the evidence can establish.

## 4. Suggested editorial changes for a later revision

- The opening status note points to §11 for open claims. In the reviewed revision they are in §12.
- Clarify the meaning of the M-Regulatory row across §§6, 7 and 11. Say which transitions require blocking checks, which only require records, and who sets that policy.
- Distinguish an unknown source universe from one independently known to be complete.
- Treat human authorization, independence of review and detection performance as separate dimensions.
- Distinguish failure propagation within a single forward pass from recovery through feedback and from changes to future inputs across releases.
