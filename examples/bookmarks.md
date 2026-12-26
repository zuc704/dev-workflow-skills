# Moving bookmarks

One fictional exercise for planning, reviewing and checking a change.

## Feature walkthrough

**Request.** Move selected bookmarks to an existing folder. Keep their order and tags.

**Plan.** Reuse the folder picker and preserve the original list order. Leave unselected bookmarks in place. Assume new arrivals go at the end of the folder.

**Tasks.** Extend the move action to accept the selection. Reopen the destination and check order and tags.

## Review examples

- **Design.** The picker already lists existing folders. A second folder prompt adds a step without changing the choice.
- **Completion.** Select the last bookmark first. Does the result follow the original order or the click order?

## Common mistakes

Clicking in list order hides a sorting bug. Checking only the updated screen can miss a failed save. Reverse the clicks and reopen the folder in a fresh session.
