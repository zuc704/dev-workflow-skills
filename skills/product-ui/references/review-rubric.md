# Product UI review rubric

Use this after rendering the interface. Record evidence and actionable defects, not impressions such as "looks clean."

## Interaction

- Every affordance maps to one understandable action or navigation target.
- Control type matches the choice: action, navigation, binary setting, one-of-many option, mode, or view.
- The primary action is clear; secondary and destructive actions are correctly ranked and placed.
- Loading, empty, partial, success, error, permission, and disabled states are coherent where applicable.
- Input survives recoverable failures; duplicate submissions and accidental destructive actions are handled.
- Back, escape, cancel, close, focus restoration, and deep-link behavior match the host application.

## Content

- Headings, labels, values, status, and helper text each perform one job.
- Buttons use concrete verbs and retain vocabulary in confirmations and status messages.
- No prose explains an obvious feature, placement, shortcut, or interaction.
- Helper text exists only for constraints, consequences, unusual formats, or recovery.
- Errors identify the problem and next step. Empty states distinguish no data from no results.

## Layout and visual system

- Related elements share visible edges or baselines; icons are optically centered.
- Spacing, control heights, radii, and density come from a coherent scale.
- Typography and spacing establish hierarchy before decoration.
- Borders, cards, shadows, pills, accents, and motion each carry meaning.
- State transitions do not cause avoidable layout shift.
- Long labels, realistic data, localization expansion, and zoom do not collide or clip.

## Accessibility

- Semantic elements and accessible names are present.
- Keyboard order is logical and focus is always visible.
- Dialogs, menus, popovers, and disclosures manage focus and escape correctly.
- Status and validation changes are announced when necessary.
- Contrast is sufficient; color is not the sole signal; reduced motion is respected.
- Touch targets and pointer alternatives fit the supported platforms.

## Responsive evidence

Capture and inspect:

- A representative wide desktop viewport.
- A compact mobile viewport.
- An intermediate width for complex layouts.
- A failure, empty, or loading state in addition to the happy path.

Check wrapping, overflow, truncation, scrolling, sticky elements, overlays, virtual keyboards, safe areas, and zoom or text scaling.

## Severity

- **Blocker:** prevents the primary task, loses data, creates an inaccessible path, or hides a critical action.
- **Major:** interaction is misleading, a required state is absent, or layout breaks under realistic content or width.
- **Minor:** local alignment, copy, hierarchy, or consistency issue that does not block the task.

Return findings in severity order with the state, viewport, reproduction step, and expected behavior. If no defects remain, list the states and viewports actually verified.
