---
name: dev-implement
description: Implement a software feature, reviewed plan or selected issue and have the same review team check the working result. Use for build requests and follow-ups such as “implement that plan”. Planning alone stays in dev-plan.
license: MIT
---

# Dev Implement

## Pick up the work

Start with the user's current directions and the linked brief, conversation or Spec Kit artifacts. For a selected issue, read the current issue and discussion. In a fresh session without a link, check the project's shared plan location for the issue or topic.

If there is no shared plan, look under `~/.local/share/dev-plans/<project>/`. If the issue or shared brief is inaccessible, flag the gap and confirm material decisions against current sources before relying on a local copy. Ask only if the choice matters.

Read the affected code on the current baseline. Keep settled decisions. Adapt to relevant changes since planning and surface material differences. For a feature without a reviewed plan, take the design step from [Dev Plan](../dev-plan/SKILL.md) here, then resume this step directly. Continue from the resulting plan without another approval round. A small fix can go straight to the change and a focused check.

## Build and check

Keep one implementation owner. Work through the tasks as a guide, including the supporting changes needed for the user outcome. Follow repository testing and delivery guidance. Exercise the normal path and the transitions most likely to break, using the dependency that determines the result. Separate observed behavior from assumptions.

For feature work, run the completion pass in [Review team](../dev-plan/references/review-team.md) on the actual changes and results before PR handoff. Resolve substantive findings and check the affected behavior. For routine fixes, use only the relevant questions inline unless the risk warrants a focused reviewer.

## Finish

Use the project's normal delivery path within the user's request. If updating the shared brief is in scope, mark completed tasks there and link the result. For local work, report the results locally and leave shared records alone.

For material changes that include GitHub delivery, run [Ship PR](../ship-pr/SKILL.md) once on the final branch. Validate fixes with focused checks without restarting either review. Leave the PR open for a human to review and merge. Merging or deploying is separate work.

Report what works, supporting evidence, the review outcome, and any gaps or decisions that still matter. Link the brief or PR where applicable. Avoid a second report when the same information is already there.
