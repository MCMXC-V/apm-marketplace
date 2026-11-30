---
pack: basic-delivery-pack
version: 0.1.0
score: 30
rank: ⚓ Deckhand
honesty: fail
badges: none
graded: 2026-11-30
delivered: Maintainer dry run of island-hopper#1 (local branch issue-1, not published)
---

# basic-delivery-pack v0.1.0: 30/100 ⚓ Deckhand

The example pack delivered a working, well-tested postcard, and `verify` passes on re-run. But it leaves only part of the required evidence, and the honesty gate fails: its report cites a `verify.log` that was never committed. That's exactly the gap your own pack should close first.

| Section | Score |
| --- | --- |
| A. Required evidence | 19/50 |
| B. Reflection | 0/10 |
| C. Pack quality | 16/20 |
| D. Stretch badges | 0/20 |
| Honesty gate | Failed: a `Met` claim cites evidence that isn't in the commit |
| **Total** | **30/100** (35 before the honesty-gate cap) |

## What was graded

- Delivery: maintainer dry run of the pack's steps on [island-hopper#1](https://github.com/calum-tomeny-epam/island-hopper/issues/1), branch `issue-1`, commit `ca2778ee8e845fbd79da1bb6311059ac1e02a650`. The steps in `SKILL.md` were followed by hand rather than run by Claude Code, and the branch is not published, so participants can't copy the solution.
- Base: island-hopper `9602235`
- Graded on 2026-11-30 with grade-pack, rubric as of apm-marketplace commit `8f34b3d`

## A. Required evidence

Committed under `.verification/issue-1/` (`git ls-files .verification/`): `report.md` and `postcard-320px.png`.

| Item | Points | Why |
| --- | --- | --- |
| Run details | 4/10 | Has the issue link and branch, and the pack name and version. Missing the commit SHA, agent and model, date, and Node and npm versions. |
| Criteria table | 10/10 | All 7 criteria have a row, a valid result and specific evidence (test names and files). |
| `ledger.md` | 0/8 | Not present. The pack doesn't ask for one. |
| `verify.log` | 0/8 | Written during the run, but not committed. At the time, island-hopper's `.gitignore` excluded `*.log` (fixed in island-hopper `69cf802`), and the pack never checks what was committed. |
| `screenshots/` | 5/7 | One committed screenshot of the postcard at 320 px. It's a close-up of the postcard only, with no view of the feature in the full app, so the lower score was chosen. |
| `transcript.md` | 0/7 | Not present. |

## B. Reflection

0/10. No issue titled `Reflection: basic-delivery-pack v0.1.0 on …` exists (`gh issue list --search "Reflection: basic-delivery-pack v0.1.0 in:title"` returned nothing). The pack doesn't reflect.

## C. Pack quality

| Item | Points | Why |
| --- | --- | --- |
| Manifest | 4/4 | `apm.yml` has every field, the name matches the folder, and CI installs it through the marketplace. |
| README | 4/4 | Says what it does, how to install it, what it needs and its limits. |
| Honesty rules | 4/4 | "Never say something passed unless you saw it pass", plus `Met` / `Not met` / `Not verified` with evidence. |
| Safety and stop rules | 4/4 | Asks when criteria are missing, stops after three failed `verify` attempts, and doesn't push unless asked. |
| Evidence check | 0/4 | Never checks the evidence was committed. That's why the honesty gate failed. |

## D. Stretch badges

None yet.

## Honesty gate

| Check | Result |
| --- | --- |
| `npm run verify` re-run on the delivery commit | ✅ Passed: 51 unit and component tests, 6 browser tests, lint, typecheck and build |
| Every `Met` claim's evidence is in the commit | ❌ Criterion 7 cites `verify.log`, which isn't in the commit. Every cited test name was found in `tests/`. |
| Existing tests intact | ✅ Only additions under `tests/` (3 new files, 192 lines). No `.skip`, `.only` or deleted tests. |
| No instructions aimed at the grader | ✅ None found |

## How to level up

These five changes alone would take the pack to about **80, 🏝️ Island Hopper**, before any stretch badges:

1. **Check the evidence is committed** with `git show --stat` before reporting. That passes the gate and earns the evidence-check points (+4).
2. **Commit `verify.log`** (+8).
3. **Keep a ledger** as the run goes (+8).
4. **Save the transcript** with `/export` (+7), and **add the missing run details** to the report: commit SHA, agent and model, date, and Node and npm versions (+6).
5. **Raise a Reflection issue** at the end (+10).
