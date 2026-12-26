# Interaction contract

Use this compact worksheet before implementing a new or behavior-heavy product surface. Answer with short phrases, not a product essay.

## Context

- Primary user:
- Screen's main job:
- Dominant next action:
- Existing patterns or components to preserve:
- Product decisions that remain uncertain:

## Objects and hierarchy

- Primary object:
- Essential information:
- Secondary information:
- Information to progressively disclose:

## Controls

| Intent | Control | Result | Placement | Keyboard/focus behavior |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

Check that each control uses the correct semantic primitive and has one clear result. Name destructive consequences and whether undo or confirmation applies.

## States

| State | Trigger | What remains visible | Next action | Announcement/focus |
| --- | --- | --- | --- | --- |
| Initial |  |  |  |  |
| Loading |  |  |  |  |
| Empty |  |  |  |  |
| Partial |  |  |  |  |
| Success |  |  |  |  |
| Validation error |  |  |  |  |
| System error |  |  |  |  |
| Permission-limited |  |  |  |  |

Delete inapplicable rows, but do not omit a state merely because it is harder to implement.

## Responsive behavior

For each main region, decide:

- Fixed, fluid, or bounded width:
- Wrap, truncate, scroll, stack, collapse, or hide:
- Smallest supported width:
- Sticky or overlay behavior:
- Long-content and localization behavior:

## Copy test

For every helper sentence, ask:

1. Does it resolve a real ambiguity, constraint, consequence, or recovery step?
2. Would a better label remove the need for it?
3. Is it beside the decision it supports?

Delete it if the first answer is no.
