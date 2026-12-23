# The missing statement of work

[Unified v3, §11](https://github.com/rororowyourboat/practical_ai_catalogue/blob/9ef0b426df0e99f53d67bafcba200e71506f5ea9/unified%20v3#L505-L588) · [Crosswalk](unified-v3.md) · [Source code](../experiments/attestation.py)

**Question.** If the planner leaves a document class out, what information would let the next verifier notice?

V3's worked example involves a master agreement, amendments and a statement of work (SOW) containing a minimum spend commitment. It distinguishes two failures, asking the wrong termination question and missing the SOW. It suggests a verifier could flag the missing evidence. Here we test what that verifier must know. The example is a synthetic data-flow exercise. It does not interpret a real agreement or provide legal advice.

## Two histories, one memo

Assume a reviewer has fixed the route as breach. Compare two executions.

| Observable | History A | History B |
| --- | --- | --- |
| Planned sources | Master, amendment | Master, amendment, SOW #4 |
| Retrieved sources | Master, amendment | Master, amendment |
| Caveat about possible SOW exposure | Missing | Missing |
| Citations | Master, amendment | Master, amendment |
| Earliest visible discrepancy against an independent register | II, scope | III, retrieval |

Any evaluator receiving only the last three artifacts sees identical inputs. Even a perfect classifier of those inputs cannot distinguish the two histories. The plan distinguishes them. A separate list of required sources establishes whether the plan was complete. If the planner and verifier both depend on an index that omits SOWs, a second pass over that index cannot certify completeness.

**The scope of a claim matters.** “Every requested record was fetched” can be true while “every required record was requested” is false. Checking the first proposition does not establish the second.

## Executable exercise

Run `python experiments/attestation.py` from the repository root. Five switches can select the wrong route, omit the SOW from the plan, drop it during retrieval, suppress an applicable caveat, or omit citations. The toy represents one record per source class. It uses fixed rules for all five stages. A real document review involves multiple versions, exceptions, access restrictions and uncertain interpretations.

| Policy | Checks | Accepted configurations | Accepted with a fault enabled |
| --- | --- | ---: | ---: |
| Schema | Citations present and equal to returned records | 16/32 | 15 |
| Local | Also check confirmed intent, retrieval against plan and caveat against available evidence | 5/32 | 4 |
| Independent | Also check the plan against a complete external register | 1/32 | 0 |

These are exhaustive counts over deliberately chosen switches. They are **not production false-acceptance rates**. There is only one clean configuration. Perfect detection by the last policy follows from how the exercise defines the faults and supplies the correct register. Remove the SOW from that register and the coverage guarantee disappears. Several switch configurations produce the same observed artifacts.

### A fault can hide another fault

When the SOW never enters the plan, the inference rule never sees its trigger. Switching the inference bug on or off produces exactly the same trace. After repairing scope, replay the case. If the caveat is still absent despite the evidence, there is a second fault. The [unit tests](../experiments/test_experiments.py) check this masking effect.

This sharpens the diagnosis in §11. A missing source can explain a missing caveat. It does not by itself explain an independent failure to include citations, a risk rating or the requested output fields. Keep multiple candidate causes until separate interventions distinguish them.

## A proposed attestation record

| Field | Example |
| --- | --- |
| Decision and scope | Review breach route, limited to a specified agreement and date |
| Claim | All applicable document classes were considered |
| Evidence independent of planner | Versioned register from the contract owner, with applicability rules |
| Evidence from execution | Planned record IDs, fetched versions, extraction failures and permission denials |
| Comparison | Required minus planned, planned minus fetched, fetched but unreadable |
| Limits | Register may be stale or exclude a side letter |
| On uncertainty | Mark source scope unresolved and escalate to the owner |
| Authority and record | Named release role, timestamp, exception rationale and review date |

A blank result and an access denial need different statuses. A complete register is rarely available. Allow “unknown” alongside “present” and “confirmed absent.” Record evidence pointers and access controls instead of duplicating sensitive material into unrestricted logs.

## The same distinction in math and code

- **Math.** A proof checker can establish a theorem from the stated assumptions. A reviewer must compare the formal statement and assumptions with the intended claim. A flawless proof of an accidentally weakened statement passes.
- **Code.** A patch can satisfy every test selected by the agent. An independently maintained behavioral contract can reveal that a compatibility requirement never entered the suite.
- **Research.** A literature review can faithfully summarize every retrieved paper while missing an entire field. Record the search boundary and include deliberate searches for contrary evidence.
