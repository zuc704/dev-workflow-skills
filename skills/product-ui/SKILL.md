---
name: product-ui
description: Implement or review product and application interfaces such as dashboards, settings, forms, tables, admin tools, CRUD flows, and multi-step workflows. Use when interaction logic, information hierarchy, alignment, concise UI copy, responsive behavior, accessibility, or visual restraint matter. Prefer this over landing-page aesthetics for operational software.
license: MIT
---

# Product UI

Build interfaces around a real task. Optimize for comprehension, predictable behavior, and quiet visual coherence. Treat styling as the expression of a sound interaction model, not a substitute for one.

Use the repository's established design system and vocabulary unless the user asks to replace them. Pair this skill with a framework-specific skill when needed.

## 1. Establish product truth

Before changing code:

1. Read the relevant route, components, state logic, tests, tokens, and nearby screens.
2. Run or inspect the current UI when practical. Capture a baseline at representative desktop and mobile widths.
3. State the primary user, the screen's single main job, and the most important next action.
4. Preserve coherent existing patterns. Do not create a parallel component library, token system, or interaction vocabulary for one screen.
5. Resolve uncertain product decisions from repository evidence or flag them instead of silently inventing behavior.

For a new or behavior-heavy surface, complete [references/interaction-contract.md](references/interaction-contract.md) before implementation. Keep it in working notes unless the user requests a design artifact.

## 2. Make the interaction model explicit

Map every visible control to a user intent and an observable result.

- Use links for navigation, buttons for actions, checkboxes for independent choices, radios or a select for one-of-many choices, switches only for settings that take effect immediately, tabs for peer views, and segmented controls for compact view or mode changes.
- Do not make decorative containers clickable or emulate controls with generic elements when a semantic control exists.
- Keep the same action name through the flow: `Publish` leads to `Published`, not `Submit` followed by `Success`.
- Make mode changes visibly persistent. Do not use a toggle when the user cannot tell which state is active.
- Put actions next to the object they affect. Separate page-level actions from row-level actions.
- Prefer a reversible action over confirmation. Confirm destructive, costly, or hard-to-reverse actions with the consequence named precisely.
- Preserve input across recoverable errors. Move focus or announce completion when the next state is not otherwise obvious.
- Do not ship inert controls, fake affordances, or hover-only essential actions. Explain a disabled action only when its reason is not apparent from the surrounding state; do not add persistent `No changes` text to explain a conventional Save action.

Define relevant states before coding: initial, loading, empty, partial, success, validation error, system error, disabled, permission-limited, and offline or stale when applicable. Distinguish "no data yet" from "no results for this filter."

## 3. Design the information hierarchy

Make the common path obvious without narrating it.

- Lead with the user's object and task, not the implementation or a welcome message.
- Give each screen one dominant action. Keep secondary actions subordinate and destructive actions separated.
- Group by task and relationship. Avoid a card for every concept, especially cards nested inside cards.
- Use progressive disclosure for infrequent configuration, explanation, and advanced controls.
- Keep operational data dense and scannable. Do not turn tables, queues, or settings into oversized marketing tiles.
- Use headings to name sections, labels to name inputs, and status text to report state. Do not make one sentence perform all three jobs.

## 4. Enforce copy discipline

Visible text must help the user decide, act, or recover.

- Use specific nouns and verbs. Prefer `Save changes` to `Submit` and `Delete bookmark` to `Continue`.
- Omit subtext when the label and context are already sufficient.
- Add helper text only for a non-obvious constraint, consequential choice, unusual format, or irreversible effect.
- Put format requirements near the field that needs them.
- Avoid feature narration, promotional filler, redundant welcome copy, and prose explaining where controls are or how obvious interactions work.
- Write errors as problem plus recovery: what failed, what remains safe, and what to do next. Do not apologize or say only `Something went wrong`.
- Keep empty states proportional. Name what is absent and offer the likely next action; do not fill the screen with a manifesto.
- Use sentence case and the product's existing terminology.

When uncertain, remove the subtext and test whether the interface remains unambiguous.

## 5. Build quiet visual coherence

For operational software, default to restraint.

- Establish one alignment spine for each region. Align related labels, fields, values, and actions to shared edges or baselines.
- Use a small set of meaningful gaps from the existing spacing scale.
- Use typography, spacing, and grouping for hierarchy before borders, shadows, fills, or color.
- Keep control heights, icon boxes, radii, and row density consistent. Optically align icons.
- Reserve pills for statuses, filters, tags, or compact selections. Do not make every label, button, and container pill-shaped.
- Avoid gratuitous gradients, glow, glass, giant headings, floating blobs, excessive rounding, decorative charts, and repeated accent panels.
- Spend visual distinctiveness in at most one context-specific element, then keep the surrounding interface disciplined.
- Keep dimensions stable across loading and state changes. Prevent collisions at supported widths and zoom levels.
- Use color semantically and never as the only signal. Meet the repository's contrast standard or WCAG AA.

Do not introduce a font, icon family, animation library, or dependency solely to make a routine product screen look more designed.

## 6. Implement the complete surface

- Use semantic HTML and native platform behavior first.
- Reuse established components and tokens; extend them only for genuinely reusable behavior.
- Tie visual variants to product meaning, not one-off styling convenience.
- Make forms submit correctly, associate labels with controls, place validation at the right scope, and prevent duplicate async submission.
- Provide visible keyboard focus, logical tab order, escape behavior, and focus restoration for dialogs, menus, and disclosures.
- Respect reduced motion. Animation should clarify state or spatial continuity, not delay routine work.
- Define what wraps, truncates, scrolls, stacks, collapses, or remains fixed. Do not rely on accidental flex wrapping.
- Preserve deep links, browser navigation, selection, scroll, and unsaved state according to host conventions.

Implement real behavior rather than a static approximation unless the user explicitly requests a mockup.

## 7. Verify behavior and appearance

Run relevant type, build, lint, and test checks. Then verify the rendered interface, not just the code.

1. Exercise the primary flow and at least one failure or empty state.
2. Test keyboard navigation and visible focus.
3. Capture desktop and mobile screenshots; include an intermediate width for layout-heavy screens.
4. Compare against the baseline or design reference. Inspect edges, baselines, control heights, wrapping, overflow, clipping, sticky regions, overlays, and state changes.
5. Check browser console and network failures where tooling permits.
6. Review at 200% zoom or an equivalent narrow viewport.
7. Use [references/review-rubric.md](references/review-rubric.md) for substantial work or an explicit UI review.

Use the feature team's UX reviewer for this pass when available. Share the screens and task before the implementation rationale. Fix concrete issues and repeat affected checks.

Do not claim the UI is polished, responsive, accessible, or complete without evidence. Report what was exercised and what remains unverified.
