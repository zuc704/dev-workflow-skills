---
name: pr-review
description: Evaluate review feedback on an identified GitHub pull request. Check bot findings against the actual changes, resolve valid issues within scope, and summarize each disposition. Use for a numbered PR, a PR URL or a ship-pr handoff.
license: MIT
metadata:
  author: GitHub Copilot
---

# Review a pull request

Use the PR number and repository from the request, URL or [Ship PR](../ship-pr/SKILL.md) handoff. Ask for missing identity when ambiguous. A local code review can stay local.

## Establish what was reviewed

Use GitHub tools or an authenticated GitHub CLI. Read the base, head repository, branch, commit and actual diff. With the CLI, set `repo` to the target `owner/repository` and `pr` to the PR number.

```sh
gh pr view "$pr" --repo "$repo" --json url,state,body,baseRefName,headRepositoryOwner,headRepository,headRefName,headRefOid
gh pr diff "$pr" --repo "$repo"
gh api --paginate "repos/$repo/pulls/$pr/reviews"
gh api --paginate "repos/$repo/pulls/$pr/comments"
gh api --paginate "repos/$repo/issues/$pr/comments"
```

Check review bodies, inline discussions and the conversation. Use the reviewer named in the request or handoff, then the project's configured reviewer. For an untargeted review with no configured reviewer, consider the substantive feedback already on the PR. Distinguish findings from progress notices and error messages. Check the reviewed commit against the current head. If the base moved, compare the current branch with the live base before acting on older feedback.

## Decide by evidence

Group duplicates and account for each finding. Trace the relevant callers and behavior beyond the anchored line. A thread can remain open after its underlying problem was fixed elsewhere. Identify a real failure, a misleading assumption or an out-of-scope suggestion. Preserve the intended behavior and skip churn that only satisfies a bot.

For each item, report its location, verdict, evidence and action. Use a concise table when several comments overlap. If nothing is actionable, say what was checked.

## Apply the requested mode

- **Evaluate only** or `no-fix` leaves code untouched. A read-only request also skips GitHub writes.
- **Fix** resolves valid in-scope findings with focused changes and tests. Before editing, verify the checkout and destination match the PR's head repository, branch and commit. If they differ, report findings and use the correct checkout for authorized edits. Preserve unrelated changes.
- **Local only** leaves fixes local and skips remote changes. `no-push` leaves fixes local. `no-comment` omits the GitHub summary.

For the normal Ship PR handoff, commit and push validated fixes once to the feature branch, then post one consolidated summary within the authorized scope. For a standalone review follow the requested write scope. Distinguish local fixes from pushed changes. Use the bot's display name without an @ mention, including in quoted findings, to avoid triggering another review.

Return the PR link, dispositions, test results, remaining gaps, commit and summary link where applicable. The owner handles the final merge. A review run ends here.
