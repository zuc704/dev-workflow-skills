---
name: dev-implement
description: Implement a software feature, reviewed plan or selected issue and have the same review team check the working result. Use for build requests and follow-ups such as “implement that plan”. Planning alone stays in dev-plan.
license: MIT
---

# Dev Implement

## Pick up the work

Use the user's current directions and the linked brief, conversation, issue or Spec Kit artifacts. For a new chat without a link, look under `~/.local/share/dev-plans/<project>/` for the matching issue or topic. Resolve ambiguity from the request and repository. Ask only if the choice matters.

Read the affected code on the current baseline. Keep settled decisions. Adapt to relevant changes since planning and surface material differences. For a feature without a reviewed plan, take the design step from [Dev Plan](../dev-plan/SKILL.md) here, then resume this step directly. Continue from the resulting plan without another approval round. A small fix can go straight to the change and a focused check.

## Build and check

Keep one implementation owner. Work through the tasks as a guide, including the supporting changes needed for the user outcome. Follow repository testing and delivery guidance. Exercise the normal path and the transitions most likely to break, using the dependency that determines the result. Separate observed behavior from assumptions.

For feature work, run the completion pass in [Review team](../dev-plan/references/review-team.md) on the actual changes and results before PR handoff. Resolve substantive findings and check the affected behavior. For routine fixes, use only the relevant questions inline unless the risk warrants a focused reviewer.

## Finish

Update the working brief's task marks and add a short completion summary when useful. Use the project's normal delivery path within the user's request. For local work, report the results locally.

For material changes that include GitHub delivery, run [Ship PR](../ship-pr/SKILL.md) once on the final branch. Validate fixes with focused checks without restarting either review. Leave the PR open for a human to review and merge. Merging or deploying is separate work.

Report what works, supporting evidence, the review outcome, and any gaps or decisions that still matter. Link the brief or PR where applicable. Avoid a second report when the same information is already there.
