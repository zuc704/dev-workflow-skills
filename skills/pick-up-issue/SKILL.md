---
name: pick-up-issue
description: Frame and plan a selected repository issue around its user outcome, evaluate meaningful alternatives, and prepare an approved approach for implementation. Use when asked to pick up or work on a specific issue.
license: MIT
---

# Pick up an issue

Make the user outcome explicit and propose the smallest coherent solution that achieves it. Treat the issue's suggested implementation as a candidate. Explicit acceptance criteria and approved choices remain binding unless the user approves a stated revision.

For feature issues, use this framing inside [Dev Plan](../dev-plan/SKILL.md) and hand authorized builds to [Dev Implement](../dev-implement/SKILL.md). Count the product review below as the team's UX review. Use one brief and the same delivery steps. Keep straightforward fixes light.

## Frame the work

Read the live issue and relevant discussion, verify the repository and current baseline, then inspect the affected flow and nearby established patterns. Check product claims against the code or authoritative source. Inspect the rendered experience when practical; disclose when only source evidence is available.

State who is struggling, their task, the observed friction, and what successful completion should become easier. Label inferred intent and unresolved facts. Distinguish:
- Required outcomes, product rules, data meaning, compatibility, and explicit acceptance criteria.
- Approved decisions and their source.
- Suggested methods, reference designs, and open choices.

A reference design can demonstrate hierarchy or usefulness without being an approved layout. Check that its information is supported by the product. If the desired value needs an absent capability, state the dependency and what the current scope can actually deliver.

## Choose an approach

For a straightforward fix, use one short plan. For material product ambiguity, normally compare a recommendation with one credible alternative. Add another only for a distinct tradeoff. Compare user benefit, fit with existing patterns, added implementation cost, and risks. Do not manufacture cosmetic alternatives or arbitrary numeric scores.

Every proposed departure must name the observed problem it addresses, expected user benefit, and added scope. Inspect adjacent steps needed to understand or complete the task; do not turn that investigation into authorization to redesign adjacent features. Stop exploring when remaining differences are matters of preference.

List proposed acceptance-criteria revisions explicitly. Do not silently reinterpret a required behavior as optional. Identify unresolved facts that would change the recommendation; continue independent work while obtaining necessary answers.

## Make the decision reviewable

For product UI, use [Product UI](../product-ui/SKILL.md) and the repository's design guidance. Ground mocks in existing components, tokens, content, and supported data. Show enough of the task journey to assess the proposal, including consequential failure or return states. Clearly distinguish illustrative scenarios from live account facts. Keep technical implementation notes outside product copy.

Use an independent product reviewer when the proposal changes primary-control hierarchy, changes a purchase or irreversible action, or chooses between user journeys with materially different tradeoffs. Routine copy, accessibility, and behavior fixes that preserve the established flow do not need a separate product review. Give the reviewer the original brief, constraints, source evidence and proposed flow or mock. Ask how this could satisfy every acceptance criterion and still fail the user's task. Note the proposal reviewed, any concrete user failure, unsupported assumption or unnecessary cost, and how it was resolved.

Bundle the recommendation, mock when needed, scope, and explicit requirement revisions into one approval decision. Apply the user's existing authorization and approval rules. Do not create extra gates for ordinary fixes or already-approved choices. When placement or hierarchy needs approval, stop before production implementation after the reviewable result is ready.

## Execute and verify

Once authorized, implement against the approved outcome and approach. Resolve implementation details autonomously. Reopen the product decision only when new evidence materially changes feasibility, scope, or the approved experience.

Verify both technical criteria and a short user-task walkthrough. Compare rendered UI with the approved mock and test relevant recovery behavior. Distinguish an agent walkthrough from actual user validation. Use the repository's delivery workflow and ship-pr when applicable; preserve any user-requested planning-only boundary.

Keep the handoff short: outcome, recommendation and tradeoff, evidence/assumptions, scope, and the decision still needed. Scale detail to the issue. Store substantial supporting evidence separately instead of expanding the skill or handoff.
