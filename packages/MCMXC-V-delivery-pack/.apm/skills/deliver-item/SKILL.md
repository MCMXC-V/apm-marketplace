---
name: deliver-item
description: Deliver a GitHub issue in this repository from start to finish. Reads the issue, implements it with tests, runs the project's verify command, and saves evidence for each acceptance criterion. Use when the user runs /deliver-item <issue-number>.
argument-hint: <issue-number> [go on without an answer]
---

# /deliver-item

Issue to deliver: `$ARGUMENTS` (the issue number, and optionally the words "go on without an answer"; the user may also say that in chat).

You are delivering one GitHub issue in the current repository. Work through the steps in order. Be honest: never say something passed unless you saw it pass in this session.

## Live ledger (applies to every step)

Keep `.verification/issue-<number>/ledger.md` as you work, not afterwards. A ledger written at the end scores half.
- Right after each stage ends (read the issue, check the start, plan, tests first, implement, verify, evidence, commit), append one row with its own shell command, before you start the next stage: `echo "| $(date -u +%H:%M) | <step> | <what you did> | <result> |" >> .verification/issue-<number>/ledger.md`. One row, one command, at the moment the stage ends. Don't collect rows and write them together, and don't write the file with an editor or in one go.
- The time is always the output of `date -u +%H:%M` at that moment. Never write a time from memory, a guess or a placeholder such as `17:1x`.
- Append only. Never delete, reorder or rewrite a row. If a row was wrong, add a new row that corrects it.
- Stages that end before the branch exists (step 1 and the start of step 2): run `date -u +%H:%M` when each ends and remember the output. Once the branch exists, create the file with the header below and add those rows with the times you noted. Put `added after the branch was created` at the start of their Action column, not in Result. Never use a time you didn't read from the clock; if you didn't note one, write `not recorded`.
- A row written later than its stage says so in its Action (`added late: ...`).
- The commit is a stage too, and its row must be in the commit: append the row for it just before you run `git commit` (Action: the commit message; Result: `committing`; the hash isn't known yet). Never skip it because the commit hasn't happened.

The layout, with examples of each kind of row, is in `ledger-template.md` in this skill's folder. Copy its header (the title and the table header) when you create the file.

## Resume a waiting run (check this before step 1)

Decide by the branch `issue-<number>` only, never by what the current checkout contains: another branch may hold a finished `.verification/issue-<number>/`, which is not a reason to stop or ask. Run `git branch --list issue-<number>`. If it prints nothing, this is a new run: go to step 1 (and step 2 starts from `main`). If the branch exists, read its ledger without switching: `git show issue-<number>:.verification/issue-<number>/ledger.md`.
- If the branch has no ledger, or the ledger's last row isn't `Waiting`, stop and ask the user. Never overwrite the branch.
- If the last row is `Waiting`, this is a run that stopped for an answer. Carry it on, don't start over:
  1. Check `git status`; if the tree isn't clean, ask the user. Then `git switch issue-<number>`.
  2. Read the ledger, and `plan.md` and `tasks.md` if they exist. Read the issue and its comments with `gh issue view <number> --comments`.
  3. Find the answer: the comments posted after the waiting commit (its time: `git log -1 --format=%cI -- .verification/issue-<number>/ledger.md`). For who and where, read `gh issue view <number> --json comments` and take the author's login and the comment's URL. If there is no such comment and the user told you to go on without an answer, follow **Go on without an answer**. Otherwise append a row `Still waiting for an answer to <question>` (Result `Waiting`), commit the ledger with the message `Still waiting for an answer on #<number>`, say so, and end the run. If the comments don't clearly answer the question, ask the user which one does; don't pick.
  4. Append a ledger row: Step = `Resume`, Action = `switched to issue-<number>, read the ledger and the plan, answer by @<login> at <comment URL>`, Result = `Carrying on from <step>`.
  5. Record the answer: in `plan.md` **Decisions** (the answer, `@<login>`, the URL), and in the report's run details (the `Clarification` line). If the answer changes the plan, add it under **Changes to the plan**. Never record it as anything but what that comment says.
  6. Carry on from the last finished step: the last ledger row whose Result isn't `Waiting`. Don't redo finished steps: don't re-run the plan, re-tick tasks or rewrite tests that exist. From step 2 skip only `git switch main` and creating the branch. Everything else in step 2 still happens, in order, before the plan: `setup` if needed and the baseline `verify`, with a `Check the start` ledger row, unless the ledger already has a `Check the start` row that passed. Never skip the baseline `verify` because the branch already exists. If a step was half done, say in a ledger row what you kept and what you redo, and why.

## Stop at a question you can't go on without

When an open question blocks the work (a `[NEEDS CLARIFICATION]` or a missing decision from step 1, or one that comes up later), don't guess and don't wait in the chat. Unless the user told you to go on without an answer (see **Go on without an answer**), stop the run so it can be carried on in a new session, maybe a day later, by someone else answering:

1. Check `git status`. If the tree isn't clean, ask the user what to do with it first. If you aren't on `issue-<number>` yet, run `git switch main` and `git switch -c issue-<number> main`. (If `issue-<number>` already exists, stop and ask the user.)
2. Create `.verification/issue-<number>/ledger.md` if it doesn't exist yet (header from `ledger-template.md`), with the rows for the stages so far, marked `added after the branch was created`. Then append the waiting row with the usual command: Step = the current step, Action = `waiting for an answer to <the question>` (with every open question, in short), Result = `Waiting`.
3. Commit what exists so the branch holds the state: the ledger, and `plan.md`, `tasks.md` and any code if you already have them. Message: `Waiting for an answer on #<number>`.
4. Print the questions, each in its own block with the part of the issue it is about, why it matters, and your recommended answer. One question per block, so each can be answered on its own. Tell the user: post these as a comment on issue #<number>, get them answered there, then run `/deliver-item <number>` in a new session.
5. Post nothing on GitHub yourself: no comment, no label, no edit. End the run. Never delete the branch of a waiting run.

## Go on without an answer (Assume)

If the user tells you to go on without an answer (in the arguments or in chat), don't stop at an open question and don't wait for one: take your recommended answer and carry on.
- Use it only when no answer was given in this run. If a resumed run finds a real answer in the comments, use that one instead.
- For each open question append a ledger row: Step = `Assumed`, Action = the question and the assumption (your recommended answer), Result = `assumption-bound`.
- In `plan.md` **Decisions**, record each as `assumed by the pack, not answered`. Never present it as the user's choice.
- In `report.md`, every `Met` whose proof depends on an assumption starts its Evidence with `assumption-bound: <the assumption>`. A criterion depends on an assumption when its test or evidence would change if the answer were different. List the assumptions in the `Clarification` line of the run details too.
- In a resumed run (a branch with a `Waiting` ledger) with no answer in the comments, do this in place of the `Still waiting` row, and say in the `Resume` row that no answer was found and you are assuming.

## 1. Read the issue

- If no issue number was given, ask for one and stop.
- Read it with `gh issue view <number> --json number,title,body,url,comments`. If `gh` is missing or not signed in, ask the user to paste the issue text and its comments.
- A comment can already answer an open question, even when the body still shows it as open. Use an answer that clearly settles it: don't stop for that question, and record it as a resumed run does (in `plan.md` **Decisions** and the report's `Clarification` line, with `@<login>` and the comment URL), plus a ledger row naming both. If the comments don't clearly settle it, or contradict each other, it is still open.
- List the acceptance criteria, numbered as in the issue.
- If there are no acceptance criteria, or some can't be checked, say so and follow **Stop at a question you can't go on without** before changing anything.
- Before changing anything, send the user a visible message with the three items below. Thinking about them or putting them in a question dialog doesn't count. Don't wait for an answer: continue with step 2. Repeat the same three items at the top of the final reply.
  - **Goal:** the issue's goal, restated in one sentence in your own words.
  - **Requirements:** what the change must do, from the whole issue text, as a numbered list.
  - **Acceptance criteria:** numbered as in the issue.  
- Mark every requirement or criterion that is ambiguous, contradictory or missing a decision as `[NEEDS CLARIFICATION]`.
- A behaviour the issue says nothing about is a missing decision too. For each new UI element, check: where it appears in the interface, how it opens, how it closes, what pressing its button again does, and what survives a reload. Every one the issue doesn't answer is its own question, with your recommended answer.
- If at least one such item is left unanswered by the body and the comments, follow **Stop at a question you can't go on without**. The only things you create before the answer are the branch, the ledger and the commit that Stop describes.

## 2. Check the starting point

- Run `git status`. If there are uncommitted changes, stop and ask the user what to do with them.
- Read the project's stack adapter: the `evidence-adapter` block in `AGENTS.md`. Note its `setup` and `verify` commands. If there's no adapter, ask the user which command verifies the project.
- Always start from `main`, whatever branch is checked out: `git switch main` before running `setup` and `verify`, then create the branch with `git switch -c issue-<number> main`. (A waiting `issue-<number>` is handled by **Resume a waiting run**, before step 1.)
- Run `setup` if the project isn't set up yet (for example, `node_modules` is missing), then `verify`. If it fails before you have changed anything, stop and report it. Don't fix unrelated problems.

## 3. Plan

- Create `.verification/issue-<number>/`.
- Before writing any code or tests, write `.verification/issue-<number>/plan.md`.
- Start with a **Decisions** section: each of those questions, the answer, and who decided it. Never record a choice as the user's if you didn't ask.
- Add a table with one row per acceptance criterion and the columns **Criterion**, **How it's met** (files and approach) and **Proof** (test file, test name and evidence type).
- Every criterion a person can see gets runtime evidence as well as a test (see **Runtime evidence** in step 6): the plan row says which moment will show it.
- Every criterion about something the user sees or does gets a browser (e2e) test, besides any unit or component tests. If it has a success and a failure outcome, test both.
- Give each non-functional requirement (for example, no network requests, no new dependencies) its own row in the table, with its proof.
- Add a **Not provable by tests** section after the table: what can't be proved by a test and how else it will be checked, or "nothing".
- Don't rewrite the plan to match the result. If the approach changes, add a **Changes to the plan** section and say what changed and why.
- Next to it, also before any code or tests, write `.verification/issue-<number>/tasks.md`: a short checklist (`- [ ] task`) of the steps that carry out the plan, tests included.
- While working, tick a task (`- [x]`) as soon as it's done, before starting the next one. Don't tick them all at the end. Leave an unfinished task unticked and say why next to it.

## 4. Implement

- **Gate:** don't create or change any file outside `.verification/` until `plan.md` and `tasks.md` exist and the ledger has the Plan row. If you find you already wrote code, stop, say so in the ledger, and don't carry on until the plan exists (never silently reorder the steps).
- **Tests first:** write the tests, run them, and add a ledger row with how many fail. Only then write the implementation.

- Make the smallest change that meets the acceptance criteria. Follow the existing code style.
- Add tests for every criterion that can be tested automatically, where and how `AGENTS.md` says tests live.
- If the runtime evidence needs a walkthrough or script, write it now, with the tests. It is code: it goes in the implementation commit, never in the evidence commit.
- Don't delete, skip or weaken existing tests. If the spec forces an existing test to change (for example an exact text now has more in it), change it only to be at least as strict, and record it under **Changes to the plan** with the reason.

## 5. Commit the code and tests

- Append the ledger row for this stage, then commit the change, the tests and the evidence walkthrough (`tests/evidence/issue-<number>.spec.ts`, it is code) with the message `Deliver #<number>: <issue title>`. Leave everything under `.verification/` out of this commit: it goes in step 8.
- This is the **implementation commit**: the last commit that changes anything outside `.verification/`. Check that `git status --porcelain -- . ':!.verification'` prints nothing. If you must change code later, commit it again and run step 6 again.

## 6. Verify

- Run the adapter's `verify` command with its output saved: `<verify> > .verification/issue-<number>/verify.log 2>&1`. Read the result. The ledger row for this stage says passed or failed and the counts (for example `passed, 46 unit and component tests, 8 browser tests`), never "see report".
- If it fails, fix the problem, commit the fix as a new implementation commit (step 5) and run it again. If it still fails after three attempts, stop and report what is failing.
- Then capture the runtime evidence (next paragraph).
- Print how many tokens were spent during the verification step.

**Runtime evidence.** For each criterion a person can see, record runtime evidence the way `AGENTS.md` describes, and cite it as `runtime` in the report. Every `runtime` row cites both the screenshots and the video files that show that criterion, for every size. Name each moment after its criterion, show the thing the criterion claims (not a neighbouring screen), and record every size and mode `AGENTS.md` asks for. When you have recorded it, open at least one image per size and check that it shows what its caption says; a video you could not watch goes under **Not verified** ("the video was recorded but not watched"), never under `Met`. Runtime evidence adds to the tests and never replaces them: a row with only runtime evidence says why no test can do the job.

## 7. Write the evidence

Only after `verify` has passed, write `.verification/issue-<number>/report.md` in the layout of `report-template.md` in this skill's folder. Put the **run details** at the top, as facts you looked up, not guesses:

- Issue: title and link.
- Pack: its name and version, read from the installed pack's `apm.yml` (under `apm_modules/`, or `apm.lock.yaml`).
- Date (UTC): `date -u +%F`.
- Repository and branch: `gh repo view --json nameWithOwner -q .nameWithOwner` and `git branch --show-current`.
- Implementation commit: `git rev-parse --short HEAD`, taken right after step 5.
- Verify: the command, whether it passed, and the counts from `verify.log`.
- Clarification: who answered the open question and where (`@<login>`, the comment URL), or `assumed, not answered: <the assumptions>`, or `none needed`.

Don't put token use or the times the user stepped in in the report: the user records those.

Then:

- the criteria table: one row per acceptance criterion, with the columns of the template
  - **Result** is `Met`, `Not met` or `Not verified`
  - **Evidence type** is exactly one of `test`, `runtime` or `static`, as described in `AGENTS.md`. If a criterion has evidence of two types, make two rows, one per type: never `test` and a screenshot in the same row.
  - `Met` needs evidence from this session, such as a test name and file, or a line from `verify.log`; otherwise use `Not verified`
  - A `Met` that depends on an assumption starts its Evidence with `assumption-bound: <the assumption>`.
  - Mark every row that depends on the assumption: also a row that only says "same tests" as another row, and every runtime row (screenshots and videos show the result of the assumption). Don't merge criteria into one row to save space, and never leave a dependent row unmarked.
- for every criterion that has no test, the reason a test can't prove it (in its Evidence)
- the files you changed
- how the result differs from `plan.md`, or that it doesn't
- the commands you ran
- anything you couldn't verify, and why

## 8. Commit the evidence and check it

- Append the ledger row for this stage, then commit everything under `.verification/issue-<number>/` on its own, after the implementation commit, with the message `Evidence for #<number>`. Don't put any code in this commit.
- Check with `git ls-tree -r --name-only HEAD .verification/issue-<number>/` that these are committed: `report.md`, `ledger.md`, `verify.log`, `plan.md`, `tasks.md`, files under `screenshots/` and files under `video/`. Also check `git show --stat HEAD`, because a `.gitignore` rule can silently drop a file.
- Say exactly what is missing, if anything, from the list above, and write `missing: none` if nothing is. A file that isn't on the list (such as `transcript.md`) is neither required nor missing. Don't hide a missing file.
- Append a ledger row with the result of that check, then fold it into the evidence commit with `git commit --amend --no-edit` (only if nothing was pushed).
- Don't push or open a pull request unless the user asks you to.

## 9. Reflect and report

- Draft the Reflection issue and show the text to the user. The title is exactly `Reflection: <pack-name> v<version> on <github-user>/island-hopper#<issue-number>` (the user is `gh api user -q .login`). The text covers: the result for each criterion, what went well and wrong with evidence, how many times the user stepped in and why, how long the run took (first to last ledger time), and one or two concrete changes to make to the pack.
- Create it only when the user says yes: `gh issue create --repo calum-tomeny-epam/apm-marketplace --title "<title>" --body "<the approved text>"`. If the user says no, say it wasn't created.
- Reply with a short summary, the acceptance-criteria table, the path to the report, and what the `git ls-tree` check found missing.
