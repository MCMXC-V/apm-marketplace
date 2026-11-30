# basic-delivery-pack

A deliberately simple `/deliver-item` skill for the Cyprus AI Upskilling Program. Use it to see how a pack works, then copy it and make it better.

## What it does

`/deliver-item <issue-number>` asks the agent to:

1. Read the GitHub issue and list its acceptance criteria.
2. Check that the repository is clean and `npm run verify` passes before changing anything.
3. Implement the issue on a new branch, with tests.
4. Run `npm run verify` and save the output.
5. Write `.verification/issue-<number>/report.md`, with one row per acceptance criterion and the evidence for each.
6. Commit everything. It doesn't push.

All of it is in one file: [`.apm/skills/deliver-item/SKILL.md`](.apm/skills/deliver-item/SKILL.md).

## Install

In your island-hopper fork:

```sh
apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace
apm install basic-delivery-pack@apm-marketplace --target claude
```

Then start Claude Code and run `/deliver-item <issue-number>`.

## What it needs

- The `gh` CLI, signed in, so it can read the issue. Without it, the skill asks you to paste the issue text.
- Node.js and the Playwright browser (see the island-hopper README).
- Permission to run `git`, `npm` and `gh` commands, and to edit files in the repository.

## Known limits

It's basic on purpose. It does everything in one long skill, keeps no ledger of what happened, doesn't write tests before the code, doesn't review its own diff, doesn't take screenshots, and doesn't reflect afterwards. See [Improving your pack](../../docs/improving-your-pack.md) for ideas.
