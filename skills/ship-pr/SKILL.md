---
name: ship-pr
description: Submit a tested feature branch as one GitHub pull request, follow the project's review method and hand automated feedback to pr-review. Use for explicit PR delivery. For feedback on an existing numbered PR, start with pr-review.
license: MIT
metadata:
  author: Claude
---

# Ship a pull request

Use this for an authorized GitHub submission from the current branch. Push the branch, open or reuse one ready PR and follow the repository's review process. Leave the PR open. Installing the skill alone doesn't authorize a submission.

## Scope and options

Respect the requested base, title, focus and timeout (default 600 seconds). Pass through `no-fix`, `no-push` and `no-comment` for the review handoff. A request to avoid all pushes or comments also applies to the initial submission or trigger. For local-only preparation, finish with a local branch and draft text. For an existing PR number or URL, use PR Review directly unless a fresh review was specifically requested.

## Submit one branch

Check the active GitHub account, remote destinations, feature branch and target base. Follow repository conventions and any PR template. Review the diff, test results and uncommitted work before submitting. For a fork, distinguish the source owner from the target repository.

```sh
gh api user --jq .login
gh repo view --json nameWithOwner,defaultBranchRef
git branch --show-current
git status --short
git rev-parse HEAD
```

Push the intended commits to the feature branch. Find an open PR with the same head repository, branch and base. Reuse it or create one ready for review. For example, with the correct target, source and body file selected, run `gh pr create --repo "$repo" --base "$base" --head "$head" --title "$title" --body-file "$body_file"`. Record the PR URL, number and remote head SHA. Verify the result against the local commit.

## Request the review

Use the requested reviewer or the repository's review convention. For human review only, follow the normal handoff and return the PR link and check status. If no reviewer is specified or configured, leave the PR open and say that no review was requested.

For automated review, identify the trigger and the GitHub login that returns feedback. Reuse an applicable running or completed review on this head. If review starts automatically, observe it without a second trigger. Otherwise request it once using the selected method. Codex uses a PR comment with `@codex review`. Copilot uses a reviewer request. Record the request link or start time.

## Wait for feedback

Use the [review watcher](scripts/watch_review.py) with Python 3.9+ and an authenticated `gh`, or inspect the same sources through GitHub tools. Set `since` to the trigger's GitHub creation timestamp in UTC, or the start of the existing request. Use the full PR head SHA. Set `login` to the responding account, such as `chatgpt-codex-connector` for Codex or `copilot-pull-request-reviewer` for Copilot.

```sh
python3 scripts/watch_review.py "$repo" "$pr" "$sha" "$since" --reviewer "$login" --timeout 600
```

Run that command relative to this skill directory. The helper only reads GitHub. Exit 0 identifies a submitted review, 3 a conversation reply for inspection, 4 a changed head, 2 a timeout and 1 a read failure. A reply alone doesn't establish that a review ran.

- Check submitted reviews, the PR conversation and inline findings. Match the reviewer, time and reviewed commit. A completed receipt with inline findings still needs evaluation. For plain comments, inspect the body for actual findings or an explicit no-findings result covering this head.
- A running summary or reaction indicates progress. Keep waiting within the original time budget. A quota notice, setup error or timeout means the result is unavailable. Report that separately from a completed review with no findings. If the PR moved, say which commit was covered.
- Use a configured fallback only within the user's request. Avoid triggering another review merely because the first one is slow.

## Hand off once

Give [PR Review](../pr-review/SKILL.md) the repository, PR number, reviewer login, reviewed commit, evidence links and options. That skill owns the single fix push and summary. Return the PR link, review outcome, checks and remaining gaps. Leave CI status explicit if pending. Stop before merge or deployment.
