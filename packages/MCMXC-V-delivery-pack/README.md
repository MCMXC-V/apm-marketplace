# basic-delivery-pack

A deliberately simple `/deliver-item` skill for the Cyprus AI Upskilling Program - Agentic Software Delivery. Use it to see how a pack works, then copy it and make it better.

## What it does

`/deliver-item <issue-number>` (add `go on without an answer` to assume instead of stopping) asks the agent to:

1. Read the GitHub issue, list its acceptance criteria and mark what is unclear. At a question it can't go on without, it stops: it commits a ledger row `waiting for an answer to <question>` on branch `issue-<n>` and prints the question. You post it on the issue.
2. In a new session, `/deliver-item <n>` resumes from that branch: it reads the ledger, the plan and the answer (`gh issue view <n> --comments`), records who answered and where, and carries on.
3. Check that the repository is clean and the verify command (from `AGENTS.md`) passes before changing anything.
4. Write `plan.md` and `tasks.md`, then the tests (and watch them fail), then the change.
5. Commit the code and tests, then run verify (`verify.log`) and capture the runtime evidence.
6. Write `report.md`: run details (issue, pack name and version, date, branch, implementation commit, verify result, who answered), and one row per criterion with a result, one evidence type and the evidence. A row that rests on an assumption says `assumption-bound`.
7. Commit the evidence on its own, check it with `git ls-tree` and say what is missing. Keep a live `ledger.md` all along.
8. Draft the Reflection issue and create it only when you say yes. It never pushes.

The rules are in [`.apm/skills/deliver-item/SKILL.md`](.apm/skills/deliver-item/SKILL.md); the layouts are in `report-template.md` and `ledger-template.md` next to it.

## Install

In your island-hopper fork:

```sh
apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace
apm install basic-delivery-pack@apm-marketplace --target claude
```

Then start Claude Code and run `/deliver-item <issue-number>`.

## What it needs

- The `gh` CLI, signed in, so it can read the issue. Without it, the skill asks you to paste the issue text.
- A repository with an `AGENTS.md` stack adapter, such as island-hopper, and the toolchain it names (for island-hopper, Node.js and the Playwright browser).
- Permission to run `git`, `gh` and the project's commands (`npm` for island-hopper), and to edit files in the repository.

## Known limits

- Token use and the times you stepped in are not in the report: record them yourself (`NOTES.md`, the Reflection issue).
- A waiting run lives on a local branch `issue-<n>`: don't delete it, and resume on the same machine. The pack never posts the question for you.
- It finds an answer only in comments created after the waiting commit; an edited older comment isn't seen.
- It has not been tested on a run that stops after the plan or after some code.
- Screen-reader behaviour and other browsers are not verified.
