---
name: dev-plan
description: Plan a software feature or substantive change with the review team. Bundle the spec, technical approach and tasks in one short Markdown brief. Use for feature planning, including a selected issue, or as the design step of a build request. Leave routine fixes light.
license: MIT
---

# Dev Plan

Give the implementer one clear answer to “what are we building, how, and how will we know it works?”

## Frame the change

Start with the user's request, later decisions and the actual project. Read the relevant repo guidance and trace the affected path. For a selected issue, use its current discussion and the framing in [Pick up an issue](../pick-up-issue/SKILL.md). For UI, apply local design rules. Reuse any existing brief, mock or acceptance criteria.

Use Spec Kit when the user requests it or a very large feature needs coordinated specs across independently deliverable parts. Follow local instructions about invoking it. In that case review the existing design and tasks in place, without a second brief. A migration or a change across several files alone is ordinary feature work. For small fixes, a sentence about the change and its check usually suffices.

## Write one brief

Aim for one screen. Adapt the following to the work and omit empty sections. Put the actual product decisions before the implementation choices.

```md
# <Outcome> · <project and issue or request>

## Spec
Who needs to do what? What changes, what stays working, and what is outside this request?
Give observable examples of success and any consequential edge case.

## Plan
Which existing data, code paths and UI own the change? What is the simplest approach that preserves the intended behavior and meaning of the data?
Note the assumption or tradeoff that could change the outcome, if any.

## Tasks
- [ ] <Concrete change with location>
- [ ] <Exercise the outcome and relevant regression>

## Design review
<Short findings and decisions, with the basis for each applicable sign-off>
```

Run the design pass in [Review team](references/review-team.md) on the draft. Fold accepted changes into the brief and keep the summary short. When an open choice changes what users can do or what a value means, recommend what fits their task. Keep that product choice separate from engineering simplifications. Settle routine details directly.

## Hand off

Use the requested location or existing brief. For team handoffs, follow the project's convention for the source issue or a tracked file. Include the request or issue link, the agreed decisions and enough context for another developer to resume. Link to the brief. Keep one working copy.

Write to shared systems only within the authorized scope. For local work, return the brief with its intended destination if sharing it would require a separate action. If there is no shared convention, keep a same-turn brief in the conversation or save a standalone plan in `~/.local/share/dev-plans/<project>/<issue-or-topic>.md`. Use the repository name across worktrees.

For planning alone, finish with the brief and any real decision. An approved plan by itself doesn't start coding. If implementation was requested too, continue to [Dev Implement](../dev-implement/SKILL.md) at the build step under that authorization.
