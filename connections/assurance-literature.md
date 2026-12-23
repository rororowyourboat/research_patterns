# Academic connections to Unified v3

[Crosswalk](unified-v3.md) · [Validation plan](validation.md)

The unit of analysis matters. A study of what a user understands, a safety argument about an ML component and a review of one consequential decision supply different kinds of evidence. These notes identify where the transfer is strong and where an argument still needs testing. The DOI references to Parasuraman and Rasmussen below are conceptual reading leads. The contestability comparison uses the published abstract. The linked arXiv papers were inspected in the relevant sections.

## Capability and inspectability

**What is observable?** [Lipton, The Mythos of Model Interpretability](https://arxiv.org/pdf/1606.03490v3), §3, separates transparency about how a model works from explanations constructed after the fact. [Doshi-Velez and Kim](https://arxiv.org/pdf/1702.08608v2), §§3.1–3.3, distinguish domain experts doing the real task, people doing simplified tasks and evaluation by proxy without people. A log-completeness score is a proxy. A reviewer successfully reconstructing a contested decision under realistic time constraints is much closer to v3's stated goal.

**Does higher capability require less inspection?** [Rudin](https://arxiv.org/pdf/1811.10154v3), especially Figure 1 and the surrounding discussion, challenges a necessary accuracy–interpretability tradeoff in supervised learning. That critique concerns models and meaningful features. V3 addresses integrated sociotechnical systems. The paper supplies a reason to compare alternatives on both axes before assuming the direction of change.

**A closer intervention.** [Wu, Terry and Cai, AI Chains](https://arxiv.org/pdf/2110.01691v3), §5 and Figures 5–6, compared a chaining interface with a sandbox in a 20-person study. Participants rated perceived transparency 5.4 versus 3.8. Independent raters preferred the chaining outputs in 85% and 80% of comparisons, respectively. The interface enabled targeted correction. Giving people more control and structure can improve both their experience and the result. The study used writing and learning tasks. It does not test formal institutional reconstruction or isolate decomposition from every interface affordance.

**A rationale is weak evidence of causation.** [Turpin et al.](https://arxiv.org/pdf/2305.04388v2), §3, changed input features such as answer ordering. Answers and explanations changed, yet explanations could omit the influence of the perturbation. For v3 this suggests asking for observable artifacts such as source identifiers, selected premises and replayable checks. A fluent account generated after a decision cannot by itself establish which evidence influenced it.

## Representation and loss

**Measurement.** [Jacobs and Wallach, Measurement and Fairness](https://arxiv.org/pdf/1912.05511v3), §3, distinguish consistency of measurement from validity of the construct being measured. In v3 terms, a stable Map can operationalize the wrong thing. A contract index that consistently represents only the master agreement misses obligations elsewhere. A View can also exclude relevant records even when the Map permits them. This is a mapping of concepts, not a claim that the authors use v3's vocabulary.

**Failure location.** [Suresh and Guttag](https://arxiv.org/pdf/1901.10002v5), Figure 1 and §3, distinguish historical, representation, measurement, aggregation, learning, evaluation and deployment bias. The framework spans a system's lifecycle. FCTAF describes operations within a task. A deployment incentive can create the condition for a future source omission. This is one reason to trace both a single execution and changes between releases.

**Equivalent scores can conceal different behavior.** [D’Amour et al., Underspecification Presents Challenges for Credibility in Modern Machine Learning](https://arxiv.org/pdf/2011.03395v2), introduction and stress-test design, study predictors with similar in-distribution performance and different behavior under relevant stress tests. Try two pipelines with similar aggregate answer scores, then remove a document class, introduce conflicting versions or change the output audience. This tests which losses the aggregate score hides.

## Stages and diagnosis

**Earlier automation models.** [Parasuraman, Sheridan and Wickens (2000)](https://doi.org/10.1109/3468.844354) distinguish information acquisition, information analysis, decision and action selection, and action implementation. V3 gives intent and source scope explicit stages. Its transduction stage can deliver an artifact without executing the action. Keep authorization to act separate from producing an answer.

**The strongest match to stages III–IV.** [Ru et al., RAGChecker](https://arxiv.org/pdf/2408.08067v2), §§3.3 and 4.4, separates claim-level evidence recall, relevant-chunk precision and generator behavior. Increasing retrieved chunks from five to twenty raises claim recall from 61.5 to 77.6 and faithfulness from 88.1 to 92.2 in their comparison. Noise sensitivity rises from 34.0 to 35.4 and overall F1 moves from 51.7 to 53.4. An upstream metric can move substantially while the final metric moves little. The reference claims are available to the benchmark evaluator. A deployed retriever generally lacks a complete answer key.

**Why stage II needs its own evidence.** [LeanDojo](../papers/formal.md) explicitly limits which premises are accessible. In the contract example, distinguishing an inaccessible source from a poorly ranked source requires a source manifest from outside the retrieved set. Claim recall alone cannot tell us which caused the miss.

**How to validate a failure taxonomy.** [Cemri et al., Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/pdf/2503.13657v3), §3, developed 14 failure modes in three broad categories using 150 traces. They report average Cohen's κ of 0.88 in final human agreement rounds and 0.77 for the automated annotation comparison. Their design, inter-agent and verification categories cut across FCTAF. Two reviewers may agree on where a symptom occurred but disagree on its cause. Measure those agreements separately before using frequency counts.

## Evidence and accountability

**Assurance case.** [Hawkins et al., AMLAS](https://arxiv.org/pdf/2102.01564v1), Figure 1 and Stage 5, Activities 13–14, connect requirements, verification evidence and an argument for why the evidence supports a safety claim. Verification should have adequate independence from development. The process allows revisiting data, learning or requirements after verification. Translate an attestation surface into a claim, its scope, evidence, known ways the evidence might mislead and a response when evidence is absent. A complete event log alone cannot supply that argument.

**Institutional audit.** [Raji et al., Closing the AI Accountability Gap](https://arxiv.org/pdf/2001.00973v1), §4 and Figure 2, organize internal audits around scoping, mapping, artifact collection, testing and reflection (SMACTR). These five activities concern how an organization audits a system. FCTAF's five stages concern how an answer is produced. One audit can inspect many executions and compare the specified checks with the ones that actually ran.

**Contestability.** [Alfrink et al., Contestable AI by Design](https://doi.org/10.1007/s11023-022-09611-z) frame responsiveness to human intervention throughout the lifecycle as a design feature. V3's three signals ask when reconstruction is important. Add a question about what a challenge can change. An affected party may need access to evidence, a route to correction and a reviewer who can reverse the outcome.

**Drift.** [Rasmussen, Risk management in a dynamic society](https://doi.org/10.1016/S0925-7535(97)00052-0) is an earlier systems-safety reference for migration under competing pressures. V3 suggests a measurable AI instance, gradual removal or weakening of checks while obligations remain fixed. This is an analogy and a research lead. Establishing prevalence requires release histories, including projects where the controls improved.

## What a human signature means

[Buçinca, Malaya and Gajos](https://arxiv.org/pdf/2102.09692v1), Table 2 and discussion, analyzed 199 participants in an AI-assisted nutrition task. On wrong AI predictions, overreliance for identifying the carbohydrate source fell from 0.64 with simple explanations to 0.48 with cognitive forcing designs. For the overall task the corresponding 0.30 versus 0.26 difference was not significant. Reducing one type of error did not ensure better overall performance.

This is a limited analogy for expert review. It motivates measuring the actual review procedure. Compare independent assessment before showing the recommendation with immediate exposure. Include wrong recommendations and missing evidence. Report errors caught, good outputs blocked, time and authority to intervene. A signature can establish responsibility even when it adds little independent detection.
