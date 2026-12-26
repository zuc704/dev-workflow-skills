# Development workflow skills

Seven skills for coding agents, from the first issue to a pull request ready for human review. One agent owns the change. Independent reviewers check the design and the working result, once each.

Start with a request like this one.

> Use `$dev-plan` to plan moving selected bookmarks to an existing folder. Preserve their order and tags. Give me the brief before writing code.

Then, when ready to build, ask the agent to **implement that plan**. A single request to plan and build can cover both steps.

```mermaid
flowchart TD
    A[Request or issue] --> B["One brief · dev-plan"]
    B --> C[Design review]
    C -->|Planning only| D[Hand off the brief]
    C -->|Build requested| E["Build and test · dev-implement"]
    E --> F[Completion review]
    F --> G[Resolve findings and check fixes]
    A -->|Small fix| H[Direct change and focused checks]
    H --> I[Delivery]
    G --> I
    I -->|Local only| J[Report results]
    I -->|Submit PR| K["Open one PR · ship-pr"]
    K --> L["Evaluate feedback · pr-review"]
    L --> M[Leave open for human review]
```

The [review team](skills/dev-plan/references/review-team.md) checks data design, simplicity, requirements, user experience and integration. The owner considers applicable feedback, fixes concrete problems and runs focused checks. A simpler implementation should preserve what the user can do. For very large efforts, the team can work from existing Spec Kit documents instead of writing another plan.

## Choose a skill

| Skill | When to use it |
| --- | --- |
| [dev-plan](skills/dev-plan/SKILL.md) | Turn a request into one short spec, approach, task list and design review. |
| [dev-implement](skills/dev-implement/SKILL.md) | Build from a brief, test the outcome and have fresh reviewers inspect the result. |
| [pick-up-issue](skills/pick-up-issue/SKILL.md) | Separate a selected issue's acceptance criteria from suggested solutions. |
| [product-ui](skills/product-ui/SKILL.md) | Design or check a user journey, including recovery, keyboard use and small screens. |
| [model-orchestration](skills/model-orchestration/SKILL.md) | Assign independent reviews while one agent owns the implementation. |
| [ship-pr](skills/ship-pr/SKILL.md) | Push a feature branch, open or reuse a ready PR and request one review. |
| [pr-review](skills/pr-review/SKILL.md) | Evaluate feedback on an identified PR, address valid findings and explain the outcome. |

## Install

Copy the seven directories inside [skills](skills) into the host's skills directory as siblings. Keep the reference files and scripts with each skill. For example, from this checkout on macOS or Linux, install into a fresh project with the following commands. Substitute the target project path.

```sh
project=/path/to/project
mkdir -p "$project/.agents/skills"
cp -R skills/. "$project/.agents/skills/"
cp LICENSE "$project/.agents/skills/dev-workflow-skills-LICENSE"
```

For a personal installation, use the host's user skills directory instead, such as `~/.codex/skills/` or `~/.claude/skills/`. If skill names already exist, compare the versions before copying. Open a fresh session in the target project. The examples use Codex's `$skill-name` notation. Other hosts can follow the same `SKILL.md` files.

To use this workflow by default, add the following to the project's agent instructions.

> Use dev-plan for feature design and dev-implement for requested builds. Review the design and result once each with the applicable reviewers. Keep small fixes direct. For material changes that include PR delivery, use ship-pr once and leave the PR open.

## Working with GitHub

The planning and implementation steps can run locally. For GitHub delivery, use an authenticated GitHub CLI or equivalent GitHub tools and a configured reviewer. The optional [review watcher](skills/ship-pr/scripts/watch_review.py) uses Python 3.9+ and a `gh` version with `api --paginate --slurp`. Its requests are read-only.

A normal `ship-pr` run can push a branch, open a PR, trigger a review, push fixes and post one summary. To inspect existing feedback without writing to GitHub, ask for `$pr-review` with a PR URL and “evaluate only, no comments.” Neither workflow merges or deploys.

Run the offline watcher tests from the repository root with `python3 -m unittest discover -s tests`.

## Origin and license

This collection packages personal development workflows maintained by [zuc704](https://github.com/zuc704). The first commit records the portable edition. The PR skills retain the source files' author labels for Claude and GitHub Copilot. The workflow and portability edits were developed with AI assistance.

Released under the [MIT License](LICENSE).
