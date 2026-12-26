---
name: model-orchestration
description: Coordinate independent feature reviewers while keeping one owner for implementation, integration and verification. Use when deciding what to delegate during design or completion.
license: MIT
---

# Model orchestration

## Keep ownership clear

One agent owns the workflow from request to result. Keep a coupled state machine, user journey or transaction together even if the files are spread across packages. The owner integrates changes and checks the result. A standalone small fix usually needs only the owner.

## Split the review

For feature work, use the [review team](../dev-plan/references/review-team.md) once on the design and once on the implementation. Use available host tools and the user's chosen model and effort settings. Run independent, read-only assignments in parallel where supported. Reviewers return findings to the owner and leave delegation there.

Give each reviewer the objective, project constraints, relevant source locations, proposed plan or actual changes, and one question they can answer independently. Include what they may inspect or run. Give completion reviewers the test evidence and a fresh look at the work before sharing earlier conclusions. If working solo, describe the review as your own.

## Resolve findings

Choose among competing recommendations by comparing them with the requested behavior. A concrete reproduction carries more weight than a vote. If a reviewer proposes removing a guard, identify what already handles its failure case. Bring a product tradeoff back to the user when it materially changes the result.

Check the normal path first, then transitions most affected by the change. For example, when editing a playlist, verify that reordering a track persists after reload and preserves the other tracks. Use the actual storage path for a persistence claim. Explain what remains untested. A targeted check of a fix usually finishes the work.
