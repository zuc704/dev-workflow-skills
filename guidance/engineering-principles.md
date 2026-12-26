# Engineering principles

## Keep decisions traceable

Start with what the user needs to accomplish and what already works. Check the current implementation and the project's decisions. If an issue proposes a solution, separate that suggestion from the behavior the user needs. Carry this distinction into reviewer assignments and handoffs.

Settle routine engineering choices directly. When a choice changes the outcome, explain the tradeoff and recommend a path. If a deadline puts the agreed scope at risk, identify the constraint early. Get agreement before substituting a mock or dropping behavior.

## Simplify without changing the feature

Give each fact a clear owner. Model the relationships the product needs and leave room for known extensions. Before adding another copy, decide when it could diverge and which value would win.

For a proposed guard, ask which failure it prevents and where that failure is already handled. Remove duplicate work when the remaining path preserves the same behavior. A change to data meaning, access or user effort is a product decision.

## Distinguish constraints from recommendations

Follow applicable policies and technical constraints. Identify the source when they affect behavior. If you discover a concern, describe the consequence and propose a proportionate response. Preserve existing capabilities unless the request or an applicable constraint calls for a change.

When delegating, give reviewers the original goal and the evidence for each constraint. Keep preferences open to challenge.
