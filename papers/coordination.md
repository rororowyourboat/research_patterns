# Which information should survive a handoff?

[Practical guide](../field-guide.md) · [Formal search](formal.md) · [Software](software.md)

There are at least four candidates for shared memory. A raw transcript, a diagnosis, a checked fact and an executable tool have very different maintenance costs.

## Yang et al. · SWE-agent

[Paper, v3](https://arxiv.org/pdf/2405.15793v3) · Table 3 and Figures 5–6.

The agent sees a file viewer, search actions, editing commands and observations. Interface choices change both what the model can do and how many turns it spends navigating. On SWE-bench Lite the authors report 18.0% resolved with summarized search, 12.0% with sequential browsing of matches and 15.7% with the special search interface removed. They observed agents repeatedly stepping through results until the budget was exhausted.

The context comparison reports 18.0% with the last five observations versus 15.0% with full history. A 100-line viewer scores 18.0%, compared with 14.3% for 30 lines and 12.7% for a whole file. These are separate comparisons against a common configuration. Their differences cannot be added. The paper does not establish a universal five-observation limit.

**Try this.** Index search results by file and symbol. Expand only the relevant neighborhood. After an edit, show the updated lines, the exact diagnostic and a pointer to the full log. Count redundant reads and navigation turns before and after the interface change.

## Shinn et al. · Reflexion

[Paper, v4](https://arxiv.org/pdf/2303.11366v4) · Tables 1–3.

An actor attempts a task. An evaluator supplies a signal. A reflection step stores text that can change a later attempt while model weights stay fixed. A reflection about the wrong test can preserve the wrong lesson.

| Hardest 50 translated HumanEval Rust tasks | No reflection | Reflection |
| --- | ---: | ---: |
| No generated tests | 60% | 52% |
| Generated tests | 60% | 68% |

The 68% result is 34 tasks, four above the baseline. The authors note that removing tests also changes early stopping. The table cannot attribute the whole difference to the content of the memory. On Python MBPP, Table 1 reports 77.1% against 80.1% for the base comparison. The generated tests themselves deserve evaluation.

**Try this.** Store a record with the observed error, reproduction, tentative explanation and a condition that would invalidate it. Retrieve the record when the same symptom appears. Reproduce it before relying on the explanation.

## Chervonyi et al. · AlphaGeometry2

[Paper, v3](https://arxiv.org/pdf/2502.03544v3) · Shared Knowledge Ensemble of Search Trees, Figure 8 and Table 4.

One branch introduces auxiliary points and asks a symbolic engine what follows. Even if it fails to prove the target, it may have derived useful facts. The system shares filtered facts about the original configuration across search trees, leaving auxiliary-point-specific facts scoped to their branch.

On IMO-AG-50 the AG2 deduction engine alone solves 16, AG2 in the earlier single-tree setup 38 and the full multi-tree system 42. Some questions are split for formalization. These are results in a specialized geometry language. Compute, tree configurations and information sharing differ across setups, so four additional successes cannot all be credited to the shared database.

**Transfer.** A coding branch can contribute a failing test against the common base revision even if its own patch fails. First replay the test on that base. Keep any fact depending on a private helper or changed schema local until its dependencies travel with it.

## Kim et al. · Towards a Science of Scaling Agent Systems

[Paper, v3](https://arxiv.org/pdf/2512.08296v3) · benchmark breakdown and Table 16.

Across 260 configurations, coordination effects vary by task. Centralized coordination moves the Finance Agent mean from 0.349 to 0.631. On PlanCraft the independent configuration moves from 0.568 to 0.170. These correspond to relative changes of +80.8% and −70.0% under the authors' reporting. They compare different configurations on different tasks.

For coding, mean SWE-bench Verified scores are 0.522 for a single agent, 0.511 for hybrid and 0.444 for independent. **Table 16 reports only 20 instances** for this evaluation, with wide intervals and individual model reversals. The average is weak evidence for a universal default. A small study should compare architectures on the same issues and include synchronization cost.

**Design to test.** Begin with independent hypotheses and one shared evaluator. Add communication only for information that changes another branch's available actions. Compare shared facts, full transcripts and isolated branches using the same total model and tool budget.

## Zhang et al. · Darwin Gödel Machine

[Paper, v3](https://arxiv.org/pdf/2505.22954v3) · §§4.2–4.4 and Figure 4.

This system changes the coding agent's software between iterations. It keeps an archive of variants that can become parents. A staged evaluation first checks basic editing on ten tasks and expands testing for promising variants. SWE-bench evaluation can reach 200 tasks. Distinguish this from repeatedly trying patches for the same issue.

After 80 iterations the paper reports 20.0% to 50.0% on its SWE-bench evaluation. On the 50-task Polyglot setup the change is 14.0% to 38.0%. On the full Polyglot benchmark it is 14.2% to 30.7%. The full benchmark includes the development subset. A separate transfer test evaluates the SWE-bench-evolved agent on Polyglot, reaching 28.9% against 14.2%.

**Transfer.** Version tool definitions, context policies and selection rules alongside model identifiers. Keep a frozen evaluation outside the editable workspace and test changes on new projects. A better agent on a repeated task set could have learned quirks of that set.
