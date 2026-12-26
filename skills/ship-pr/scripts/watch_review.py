"""Wait for a submitted GitHub review or a reply that needs human interpretation."""

import argparse
import json
import re
import subprocess
import sys
import time


def read(repo, endpoint, *, pages=False):
    command = ["gh", "api", f"repos/{repo}/{endpoint}"]
    if pages:
        command.extend(["--paginate", "--slurp"])
    result = json.loads(subprocess.check_output(command, timeout=30))
    if pages:
        return [row for page in result for row in page]
    return result


def observe(repo, pr, sha, since, reviewer):
    """Compare GitHub UTC timestamps in YYYY-MM-DDTHH:MM:SSZ format."""
    def matches(row):
        login = (row.get("user") or {}).get("login", "")
        return login.removesuffix("[bot]") == reviewer.removesuffix("[bot]")

    current = read(repo, f"pulls/{pr}")["head"]["sha"]
    if current != sha:
        return "changed", current

    reviews = read(repo, f"pulls/{pr}/reviews?per_page=100", pages=True)
    for row in reversed(reviews):
        if (matches(row) and row.get("commit_id") == sha
                and (row.get("submitted_at") or "") >= since
                and row.get("state") in {"COMMENTED", "APPROVED", "CHANGES_REQUESTED"}):
            return "review", row["html_url"]

    comments = read(repo, f"issues/{pr}/comments?per_page=100", pages=True)
    for row in reversed(comments):
        if not matches(row):
            continue
        body = row.get("body") or ""
        summary = "codex-pull-request-review-summary" in body or "codex-review-state:" in body
        stamp = row.get("updated_at") if summary else None
        if (stamp or row["created_at"]) < since:
            continue
        if summary and not re.search(r"\b(completed|failed|cancelled|canceled)\b", body, re.I):
            continue
        return "reply", row["html_url"]
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", help="OWNER/REPO")
    parser.add_argument("pr", type=int)
    parser.add_argument("sha", help="Full PR head SHA")
    parser.add_argument("since", help="GitHub trigger time in YYYY-MM-DDTHH:MM:SSZ")
    parser.add_argument("--reviewer", default="chatgpt-codex-connector")
    parser.add_argument("--timeout", type=int, default=600, help="Polling budget in seconds")
    args = parser.parse_args(argv)
    deadline = time.monotonic() + args.timeout
    while True:
        try:
            signal = observe(args.repo, args.pr, args.sha, args.since, args.reviewer)
        except (OSError, subprocess.SubprocessError, ValueError, KeyError) as exc:
            print(f"Could not read GitHub review state: {exc}", file=sys.stderr)
            return 1
        if signal:
            print(*signal)
            return {"review": 0, "reply": 3, "changed": 4}[signal[0]]
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            print("timeout: no matching review or reply observed")
            return 2
        time.sleep(min(15, remaining))


if __name__ == "__main__":
    sys.exit(main())
