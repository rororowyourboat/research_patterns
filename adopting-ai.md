# Where should a firm use AI?

[Research overview](README.md) · [Field guide](field-guide.md) · [Unified v3](connections/unified-v3.md)

Start with one decision a team makes repeatedly. Ask the person doing the work to walk through a recent routine case, an exception and a mistake that was caught just in time. **What did they know at the moment they decided, and how would the next reviewer get that context?**

An AI system can make drafting ten times faster while making the whole process slower. The work that moves to reviewers includes reconstructing context, checking evidence, resolving exceptions and taking responsibility. Design for the whole decision.

## 1. Which parts of the task can change hands?

Take a team preparing a recommendation about terminating a vendor agreement. Break the job into actions with different acceptance criteria.

| Action | Possible assignment | Condition for proceeding |
| --- | --- | --- |
| Clarify the question | Requester confirms the intended route | Distinguish breach from convenience |
| Identify relevant records | Software queries an owner-maintained register | Account for applicable agreements, amendments and statements of work |
| Find passages and draft | AI proposes claims with references | A reviewer can open the exact source versions and passages |
| Interpret conflicting obligations | Qualified reviewer evaluates alternatives | Record material uncertainty and reasons for the decision |
| Send a notice | Authorized person or workflow | Explicit approval covers this version, recipient and action |

A useful pilot may automate only the search for passages. If a stable rule or better source index resolves the bottleneck, try that first. If nobody can describe what would make an output unacceptable, keep the task exploratory until the team can define a check.

## 2. What goes wrong when teams automate too quickly?

| Pitfall | Early warning | Practical response |
| --- | --- | --- |
| Automating a broken process | The same exceptions come back faster | Remove redundant steps and resolve conflicting rules before scaling |
| Missing the real question | A polished answer addresses the wrong case or affected party | Confirm purpose, scope and who bears the consequences |
| Shared blind spots | The generator and reviewer both rely on the same incomplete index | Compare against an independently maintained inventory and test deliberate omissions |
| Mistaking fluency for evidence | Citations exist but fail to support the conclusion | Check material claims against passages, including exceptions and contradictory evidence |
| Moving the bottleneck to people | Draft volume rises while decisions wait longer | Budget reviewer time, cap intake and limit simultaneous proposals |
| Turning review into a rubber stamp | Approvals accelerate while known mistakes pass through | Give reviewers evidence, time and authority to stop. Test with deliberately flawed cases in a safe pilot |
| Losing ownership | Nobody can explain who approved an exception or reverse it | Name the release owner, escalation route and correction procedure |
| Optimizing the wrong metric | More drafts ship while rework and complaints rise | Measure correct completed decisions, time to resolution and harm from errors |
| Letting controls erode | A new model, index or workflow bypasses a previously required check | Replay representative cases after changes and sample completed decisions for reconstruction |

## 3. A compiler-like layer for AI proposals

A proof checker can verify a derivation against a formal theorem. A firm's decision may also depend on intent, missing records and authority. The compiler analogy is useful where obligations can be made explicit. Passing establishes only the conditions actually checked.

| Compiler feature | Equivalent check for a recommendation |
| --- | --- |
| Syntax | Required fields, identifiers and references are present |
| Types | Each cited record belongs to the right agreement, party and time period |
| Dependency resolution | Compare required records with the plan, then compare the plan with what was actually retrieved |
| Semantic checks | Enforce explicit rules and flag claims requiring expert interpretation. A valid citation alone cannot establish entailment |
| Diagnostics | Identify the failed obligation, expected evidence, observed gap and next responsible party |
| Incremental checking | Track dependencies so a changed amendment invalidates its affected claims and approvals. Recheck the whole case if dependencies are uncertain |

Treat **pass**, **fail** and **unknown** as distinct outcomes. An unavailable register means coverage is unknown. A missing required document blocks a completeness claim. A passing check permits the next defined step. Authorization to act is a separate decision.

### What a useful failure looks like

> **Blocked at source planning.** The independent register lists SOW #4. The plan includes the master agreement and amendment only. The reviewer cannot rule out a minimum spend obligation. The records owner must confirm applicability and supply the current version before the recommendation can be reconsidered.

If SOW #4 appeared in the plan but was never fetched, route the failure to retrieval instead. Both paths can produce the same final memo. The [executable case study](connections/case-audit.md) shows why retaining the plan matters.

## 4. Can reviewers absorb the output?

Consider an illustrative team with **six reviewer-hours available per day**. A review takes 12 minutes including time spent reopening sources. The team can handle 30 cases per day at most, before interruptions or rework.

| Scenario | Drafts per day | Cases needing review | Review hours per day | Daily backlog growth |
| --- | ---: | ---: | ---: | ---: |
| Before automation | 20 | 20 | 4 | 0 |
| Faster drafting, unchanged review | 80 | 80 | 16 | 50 |
| Same volume, 25% routed to review | 80 | 20 | 4 | 0 |
| Routed cases now take 24 minutes each | 80 | 20 | 8 | 5 |

The last row captures a second-order effect. When routine cases disappear, the remaining queue can be harder. Measure review time by case type. Include time to reconstruct context, investigate disagreements and redo work.

The routing example assumes policy permits routine cases to proceed without individual review. Where sign-off is mandatory, limit intake or add qualified capacity. Keep headroom for bursts. When the queue exceeds its agreed limit, pause new drafting or revert to the existing process. Never silently lower the acceptance standard.

### What should arrive with each proposal?

- The decision requested, affected party, deadline and what changed since the last review.
- Material claims linked to versioned evidence, including contrary evidence and missing records.
- Checks performed, unresolved exceptions and the limits of each check.
- The specific judgment needed, who can make it and how to challenge or reverse the outcome.

Put the decision and exceptions first. Keep source documents available for inspection with appropriate access controls. A reviewer should be able to disagree without rebuilding the entire investigation.

## 5. How to run the first pilot

1. **Baseline the existing process.** Record completed cases, human minutes by role, elapsed time, rework, queue age and material errors. Include abandoned cases.
2. **Run in shadow mode.** Produce recommendations without acting on them. Include routine, ambiguous and high-consequence cases. Test missing sources, stale versions and plausible but unsupported claims.
3. **Review independently.** On a sample, ask reviewers to judge the original evidence before seeing the AI recommendation. Measure missed errors and incorrect blocks. Audit routine cases as well as escalations.
4. **Agree on release and stop conditions in advance.** Name the owner and thresholds for correctness, queue age and reviewer workload. A missing required approval should block the action. Rehearse reverting to the existing process.
5. **Monitor after release.** Compare outcomes by case type and affected group. Recheck after changes to models, tools, sources and staffing. Ask an independent reviewer to reconstruct a recent decision from the retained record.

**Decision for the team.** Expand only when the workflow meets its quality and accountability obligations at a sustainable workload. If drafting speeds up while safe decisions slow down, the pilot has identified the next bottleneck.

## Evidence behind the guide

The workflow and capacity example are design proposals. The figures above are illustrative. See the [software and developer productivity papers](papers/software.md), [human oversight and assurance research](connections/assurance-literature.md) and [proposed validation studies](connections/validation.md) for the evidence and its limits.
