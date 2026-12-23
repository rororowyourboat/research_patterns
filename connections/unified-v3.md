# What Unified v3 adds to the research patterns

[Read the original framework at the revision reviewed](https://github.com/rororowyourboat/practical_ai_catalogue/blob/9ef0b426df0e99f53d67bafcba200e71506f5ea9/unified%20v3) · [Evidence notes](assurance-literature.md) · [Research overview](../README.md)

**The strongest connection is between search and assurance.** The pattern studies ask how to produce and select better answers. Unified v3 asks what a particular institution must be able to establish about a particular answer before anyone can act on it. A team can improve either dimension while neglecting the other.

Consider an opaque proof search that returns a compact Lean proof. A reviewer can independently check the theorem under recorded assumptions without reconstructing why the search tried tactic 37. In a disputed contract recommendation, a reviewer may need the exact document versions, the client's intended termination route, who authorized the interpretation and how an omission could be challenged. A correct-looking memo cannot discharge those obligations.

**A useful design question is what must be reconstructed, by whom, and for which decision.** We can specify that independently of how many models, tools or search branches generated a candidate.

## How to read this comparison

The notes below treat v3 as its author presents it, a triage and diagnosis framework with open predictions in §12. “Direct” means prior work studies substantially the same mechanism. “Analogy” means a useful transfer across domains. “Tension” identifies a narrower statement that better fits the evidence. None of these labels certify priority or validate the complete framework.

| v3 concept | Closest research connection | Assessment and design implication |
| --- | --- | --- |
| Territory, Map, View (§§3–5) | [Jacobs and Wallach on measurement](assurance-literature.md#representation-and-loss), [EvalPlus](../papers/software.md) | **Analogy.** Distinguish the intended construct, its operational representation and the partial evidence a team sees. A flawed reference can invalidate many tests at once. |
| Pragmatic, semantic and syntactic loss (§5) | [Suresh and Guttag on sources of harm](assurance-literature.md#representation-and-loss), [counterexample search](../studies/03-counterexamples.md) | **Partial.** Earlier choices constrain what can be inferred later. A valid schema can carry a false claim. A feedback edge can also trigger new evidence collection. |
| Five-stage FCTAF (§8) | [Parasuraman et al., RAGChecker and LeanDojo](assurance-literature.md#stages-and-diagnosis) | **Direct for subproblems.** Separate selecting a source universe from retrieving within it. Measure both. The five boundaries as a whole still need reliability testing. |
| Edges as attestation surfaces (§9) | [AMLAS and SMACTR](assurance-literature.md#evidence-and-accountability) | **Direct design precedent.** Make each consequential handoff an explicit claim with evidence, assumptions, owner and a defined response to failure. |
| Per-decision defensibility (§2) | [Contestable AI by Design](assurance-literature.md#evidence-and-accountability) | **Strong conceptual connection.** A record can enable a challenge. Someone also needs authority and a procedure to correct the decision. |
| Capability versus inspectability (§2) | [AI Chains and the interpretability literature](assurance-literature.md#capability-and-inspectability) | **Tension.** Some task decompositions improve both measured quality and perceived transparency. Auditability, causal understanding and reviewer confidence require different tests. |
| Human sign-off as strongest check (§9) | [Buçinca et al. on overreliance](assurance-literature.md#what-a-human-signature-means) | **Tension.** Named responsibility, detection accuracy and power to block are three properties. A person may be the accountable approver while an automated check is better at a narrow calculation. |
| Primary versus symptomatic failure (§10) | [MAST and RAGChecker](assurance-literature.md#stages-and-diagnosis) | **Direct method connection.** Annotate where an error became visible, which evidence first went missing and which checkpoint should have contained it. Confirm causal claims by replay. |
| Phase-shift drift (§2) | [Rasmussen on migration under pressure](assurance-literature.md#evidence-and-accountability) | **Analogy.** Compare the recorded obligations at release with the evidence available for later decisions. No reviewed study establishes drift as the dominant failure. |

## A practical refinement to the curve

V3 already calls its two-dimensional drawing a teaching projection. The stronger claim that integration necessarily buys capability at the cost of inspectability is testable. Separate four things before trying to fit a curve.

| Property | Operational question | Observable outcome |
| --- | --- | --- |
| Task capability | Can the system solve the intended task? | Independent success at fixed time and cost |
| Result checkability | Can another party check this artifact without trusting the generator? | Invalid artifacts accepted, valid artifacts rejected, checking time |
| Reconstruction | Can a reviewer recover the sources, assumptions and decisive actions? | Blinded reconstruction accuracy and elapsed minutes |
| Accountability | Can a qualified party challenge, block or correct the decision? | Challenges resolved with reasons, time to remedy, unauthorized releases |

A fifth question, **why the model internally produced an answer**, differs from all four. A generated rationale can fail to identify a causal influence. An external audit should rely on independently observable inputs, tool outputs, checks and recorded decisions. Do not equate an explanation with a faithful execution trace.

At fixed cost, compare the attainable combinations of these outcomes. A workflow dominated on every measure can improve on several at once. Tradeoffs among efficient alternatives may remain. An institutional requirement can then impose a minimum reconstruction or contestability standard. That gives a discontinuous **decision rule** even if the underlying engineering outcomes vary smoothly. It does not by itself demonstrate an empirical phase transition.

## How the five dimensions change our taxonomy

| v3 profile | Record before choosing a pattern | Avoid assuming |
| --- | --- | --- |
| Synthesis depth | Longest dependency path, branching and ability to verify partial steps | An open-ended task always needs a self-directed agent. Fixed evolutionary controllers can also search indefinitely. |
| Epistemic friction | Missing sources, access restrictions, extraction errors, conflicting versions | A structured database is complete or authoritative. |
| Intent variance | Number of plausible user goals **and** number of valid solutions for each goal | Multiple valid proofs imply ambiguous intent. A clear theorem may have many proofs. |
| Consequence asymmetry | Severity, reversibility, exposure and cost of abstaining | A reviewable error is automatically low impact. |
| Mission-criticality | Who can demand an explanation, required evidence, deadlines and corrective authority | Risk of harm alone determines the duty to reconstruct. A reversible decision may still be contestable. |

The clearest addition to our [taxonomy](../taxonomy.md) is the last distinction. Conversely, the pattern studies add **verification cost and coverage** to v3. Two deep tasks may have the same consequence profile yet differ dramatically in how cheaply each proposed result can be checked.

## A small change to the edge taxonomy

V3 groups deterministic, dynamic and feedback edges. A counterexample can travel backward in a fixed schema. A free-text reviewer note can also travel backward. Record these choices independently.

| Axis | Example values |
| --- | --- |
| Direction | Forward, feedback |
| Form | Typed fields, constrained text, free text |
| Check | Schema, semantic invariant, evidence coverage, expert judgment |
| Enforcement | Log, warn, block, escalate |
| Authority | Who can release, who can override, what is recorded |

A typed handoff can contain false information. Deterministic execution, schema validation and truth are different guarantees. The [worked audit](case-audit.md) shows why this distinction matters in v3's legal example.

## Claims still open

The reviewed sources do not establish a universal monotone curve, a single threshold fixed by the three signals, multiplicative interactions among the five dimensions, dominance of early-stage failures or a hard solvability ceiling. The synthesis is useful as a set of candidate distinctions and decisions. To evaluate it, [test the predictions separately](validation.md).
