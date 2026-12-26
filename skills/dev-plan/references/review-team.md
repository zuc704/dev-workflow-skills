# Feature review team

Use the same five perspectives for design and completion. The owner remains responsible for the result. Review is advice with evidence, never a vote or an approval queue.

## One pass per step

For feature work, ask a separate read-only reviewer for each relevant area. Run independent assignments together within the available slots. Skip areas with no bearing on the change. If capacity is tight, group related questions in one assignment and keep each conclusion distinct. Give data design and simplicity separate voices when they pull in different directions. For a small fix the owner can just check the relevant question.

Use [Model orchestration](../../model-orchestration/SKILL.md) with the host's normal settings. If independent review isn't available, cover the remaining questions directly, label that as owner review and continue. Reuse equivalent reviews already done at this step, such as the issue's UX review.

Send each reviewer the original objective, agreed constraints and sources, applicable project guidance, baseline and the relevant paths. Start from the affected workflow and follow callers or dependencies as needed. No routine repository-wide scan.

- **Design.** Send the proposed spec, approach and tasks. Look for the cheapest correction before coding.
- **Completion.** Use fresh reviewers with the same assignments. Send the agreed scope, actual diff including new files, and test or UI evidence. Let them reach their own conclusions before seeing previous verdicts. Revisit applicability if the change touched an unexpected area.

### Assignment to adapt

> Review <area> at <step> for <objective>. Use <sources, project, baseline and proposal or diff/results>. Check <question below>. Return a short verdict with concrete evidence. For a problem, give the consequence and smallest useful correction. A clean result is welcome. You are not alone in the codebase. Preserve others' edits. Review only. Do not spawn subagents.

## Reviewer questions

| Area | Design | Completion |
| --- | --- | --- |
| Data architecture | What owns each fact? Check identity, cardinality, normalization and how a known next use fits. Does a snapshot or duplicate have a real purpose? | Trace writes and reads across storage, contracts and consumers. Could two copies disagree, a relationship be lost or existing data move unnecessarily? |
| Simplicity | Keep the intended feature and data meaning fixed. Can an existing path replace a proposed abstraction, guard, setting or fallback? Treat a different user outcome as a product choice. | What work is duplicated? For a guard, identify the failure it prevents and what already covers it. Recommend removal when you can explain why the same behavior holds, including relevant edge cases. |
| Requirements fidelity | Trace changes in behavior, restrictions and exclusions to the request, a project decision or a real constraint. What was invented or quietly dropped? | Compare actual access, defaults, validation and side effects to the original request. Explain material security or privacy concerns separately. A broad principle alone doesn't justify a particular new restriction. |
| Product and UX | Walk the common user's task with project design rules. Could it satisfy the spec and still make the user's job harder? | Check the changed experience, including relevant account states, recovery and friction. Distinguish source inspection from seeing it run. |
| Correctness and integration | Trace the normal path end to end. What observable check would reveal a plausible failure at the affected boundary? | Follow the real callers, state changes and result. Which acceptance examples do the checks actually prove? Identify consequential gaps. |

**Simplicity example.** A text editor promises to preserve mixed line endings on save. Normalizing everything to a single line ending changes the file. If the writer already preserves line endings, remove a second reconstruction pass after checking that it handles the same inputs.

**Data example.** A library catalog can have multiple physical copies of the same edition. Keep the ISBN with the edition and a barcode on each copy. Adding a second copy then requires one new record. A general asset management system can wait.

## Resolve and move on

Use a line per area or combine short conclusions. **Approved** names the evidence. **Change** identifies a specific problem. **Decision** names a real choice for the user. **Unverified** says what couldn't be observed. **N/A** can be omitted. Keep the distinction between independent and owner review.

The owner weighs evidence against the request, resolves conflicts and records material dispositions, e.g. “Data flagged duplicate totals. Switched to the existing calculation and checked both views.” A fix doesn't need a second vote. Suggestions stay suggestions. Ask the user only when an unresolved choice changes the outcome, scope or risk. No automatic reruns, extra PR checks or new process rules from a single finding.
