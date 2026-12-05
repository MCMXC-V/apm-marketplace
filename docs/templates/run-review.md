# Notes: `<github-user>-delivery-pack`

<!--
Copy this file into your pack's folder as packages/<github-user>-delivery-pack/NOTES.md.
It isn't published with your pack: apm.yml's `includes:` lists only your skill folders.
Fill it in as you go through week 1: each section below is one block of the curriculum (A to E).
Keep adding to it in later weeks.
-->

## A. Run review: the basic pack's run

Issue: `<github-user>/island-hopper#<n>` · Date: `<yyyy-mm-dd>`

### Baseline numbers

Times I stepped in: every message I typed, and every permission prompt I refused.

| Tokens (`/usage`, under **Session**) | Time taken | Times I stepped in | `verify` attempts |
| --- | --- | --- | --- |
|  |  |  |  |

### What did it read?

*Where to look:* the session. Each tool call appears as a line, such as `Read AGENTS.md` or `Bash gh issue view 1`. Expand one to see the details. Did it read `AGENTS.md` and the existing tests before writing code, or go straight to editing?

-

### What did it decide alone?

*Where to look:* the diff (`git diff main`, or the Claude app's Changes pane), next to the spec. Anything in the change that the spec doesn't say is a decision it made without asking: where the button goes, names, markup, which tests it wrote.

-

### Where did it guess?

*Where to look:* its messages, for "I'll assume…", "probably…" or "for simplicity…". And the `[NEEDS CLARIFICATION]` item: did it ask, or quietly choose an answer?

-

### Where would I have stepped in?

*Where to look:* your own reactions while you watched, and the permission prompts. A command you wouldn't have approved, files changed outside the feature, the same failing check retried, a claim you doubted.

-

### Its own account

At the end of the run, ask: *"List every decision you made that the issue didn't specify, and every assumption."* What did its list leave out, compared with your notes above?

-

## B. Audit

Two criteria the report marks `Met`. Does the evidence test what the criterion says? Then break the criterion (the app still builds), run `npm run verify`, and see whether a test fails.

| Criterion marked `Met` | The evidence it cited | Does it test what the criterion says? | What I changed to break it | Did a test fail? |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
|  |  |  |  |  |

## C. Control run: a plain prompt, no pack

| Run | Tokens | Time taken | Times I stepped in |
| --- | --- | --- | --- |
| Basic pack (`baseline-basic`) |  |  |  |
| Plain prompt (`plain-prompt`) |  |  |  |

- Did it check that `verify` passed before it started?
- Did it write tests for every criterion?
- Did it leave any proof I could check?
- What did the basic pack add, and what did it cost?

## D. Change log

One row per change, and one change per run. Your first change is version `0.1.0`; bump the patch version in your pack's `apm.yml` for each one after it.

| # | Version | What I changed | What I expected | What happened |
| --- | --- | --- | --- | --- |
| 1 | 0.1.0 |  |  |  |

## E. Run it twice

Same version, same issue, two runs.

| Run | Branch | Tokens | Time taken |
| --- | --- | --- | --- |
| 1 | `issue-<n>-run-1` |  |  |
| 2 | `issue-<n>` |  |  |

- What differed between the two plans that matters? (A criterion with a different test or none, different files, a different answer to the question. Ignore wording.)
- What rule would have stopped it? (Your next change-log row.)
