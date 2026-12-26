# Development workflow skills

Seven skills for coding agents, from the first issue to a pull request ready for human review. One agent owns the change. Independent reviewers check the design and the working result, once each.

Start with a request like this one.

> Use `$dev-plan` to plan moving selected bookmarks to an existing folder. Preserve their order and tags. Give me the brief before writing code.

Then, when ready to build, ask the agent to **implement that plan**. A single request to plan and build can cover both steps. See the [short walkthrough](examples/bookmarks.md) for the brief, two review questions and a check that can catch a subtle ordering bug.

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
    K -->|Automated feedback| L["Evaluate feedback · pr-review"]
    K -->|Human review only| M[Leave open for human review]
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
| [ship-pr](skills/ship-pr/SKILL.md) | Push a feature branch, open or reuse a ready PR and follow the project's review method. |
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

## Set up a team project

To make the workflow the default, copy [AGENTS.md](templates/AGENTS.md) to the project root or merge the relevant lines into your current instructions. The optional [CLAUDE.md](templates/CLAUDE.md) imports that same file. Preserve any existing project instructions when adding the import.

Edit the project conventions in the template. Include local checks and the target branch. If teammates share briefs, name the issue or tracked file and when to update it. For automated PR review, specify how it starts and which GitHub login replies. For human review only, say so. These are plain instructions the skills read from the project.

The following short guides are for reference. The skills also work on their own.

| Guide | When to use it |
| --- | --- |
| [Engineering principles](guidance/engineering-principles.md) | Decide whether a proposed simplification changes the feature. |
| [Testing and evidence](guidance/testing-and-evidence.md) | Choose a useful check and describe exactly what passed. |
| [Continuous improvement](guidance/continuous-improvement.md) | Decide where a recurring lesson belongs and when to leave it out. |

## Working with GitHub

The planning and implementation steps can run locally. For GitHub delivery, use an authenticated GitHub CLI or equivalent GitHub tools. The optional [review watcher](skills/ship-pr/scripts/watch_review.py) uses Python 3.9+ and a `gh` version with `api --paginate --slurp`. Its requests are read-only.

A normal `ship-pr` run can push a branch, open a PR, trigger a review, push fixes and post one summary. To inspect existing feedback without writing to GitHub, ask for `$pr-review` with a PR URL and “evaluate only, no comments.” Neither workflow merges or deploys.

Run the offline watcher tests from the repository root with `python3 -m unittest discover -s tests`.

## Origin and license

This collection packages personal development workflows maintained by [zuc704](https://github.com/zuc704). The first commit records the portable edition. The PR skills retain the source files' author labels for Claude and GitHub Copilot. The workflow and portability edits were developed with AI assistance.

Released under the [MIT License](LICENSE).
