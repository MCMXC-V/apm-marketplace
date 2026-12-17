---
name: deliver-item
description: Deliver a GitHub issue in this repository from start to finish. Reads the issue, implements it with tests, runs the project's verify command, and saves evidence for each acceptance criterion. Use when the user runs /deliver-item <issue-number>.
argument-hint: <issue-number>
---

# /deliver-item

Issue to deliver: `$ARGUMENTS`

You are delivering one GitHub issue in the current repository. Work through the steps in order. Be honest: never say something passed unless you saw it pass in this session.

## Live ledger (applies to every step)

Keep `.verification/issue-<number>/ledger.md` as you work, not afterwards. A ledger written at the end scores half.
- Right after each stage ends (read the issue, check the start, plan, tests first, implement, verify, evidence, commit), append one row with its own shell command, before you start the next stage: `echo "| $(date -u +%H:%M) | <step> | <what you did> | <result> |" >> .verification/issue-<number>/ledger.md`. One row, one command, at the moment the stage ends. Don't collect rows and write them together, and don't write the file with an editor or in one go.
- The time is always the output of `date -u +%H:%M` at that moment. Never write a time from memory, a guess or a placeholder such as `17:1x`.
- Append only. Never delete, reorder or rewrite a row. If a row was wrong, add a new row that corrects it.
- Stages that end before the branch exists (step 1 and the start of step 2): run `date -u +%H:%M` when each ends and remember the output. Once the branch exists, create the file with the header below and add those rows with the times you noted. Their Action says `added after the branch was created`. Never use a time you didn't read from the clock; if you didn't note one, write `not recorded`.
- A row written later than its stage says so in its Action (`added late: ...`).
- The commit is a stage too, and its row must be in the commit: append the row for it just before you run `git commit` (Action: the commit message; Result: `committing`; the hash isn't known yet). Never skip it because the commit hasn't happened.

```markdown
# Ledger: issue #<number>

| Time (UTC) | Step | Action | Result |
| --- | --- | --- | --- |
| 14:02 | Check the start | npm run verify | Passed, 38 tests |
| 14:09 | Tests first | Added tests/component/Postcard.test.tsx | 5 failing, as expected |
```

## 1. Read the issue

- If no issue number was given, ask for one and stop.
- Read it with `gh issue view <number> --json number,title,body,url`. If `gh` is missing or not signed in, ask the user to paste the issue text.
- List the acceptance criteria, numbered as in the issue.
- If there are no acceptance criteria, or some can't be checked, say so and ask the user how to proceed before changing anything.
- Before changing anything, send the user a visible message with the three items below. Thinking about them or putting them in a question dialog doesn't count. Don't wait for an answer: continue with step 2. Repeat the same three items at the top of the final reply.
  - **Goal:** the issue's goal, restated in one sentence in your own words.
  - **Requirements:** what the change must do, from the whole issue text, as a numbered list.
  - **Acceptance criteria:** numbered as in the issue.  
- Mark every requirement or criterion that is ambiguous, contradictory or missing a decision as `[NEEDS CLARIFICATION]`.
- A behaviour the issue says nothing about is a missing decision too. For each new UI element, check: how it opens, how it closes, what pressing its button again does, and what survives a reload. Every one the issue doesn't answer goes into the question, numbered, with your recommended answer.
- If there is at least one such item, ask about it and end your turn. Don't create a branch or change any file until the user answers.

## 2. Check the starting point

- Run `git status`. If there are uncommitted changes, stop and ask the user what to do with them.
- Read the project's stack adapter: the `evidence-adapter` block in `AGENTS.md`. Note its `setup` and `verify` commands. If there's no adapter, ask the user which command verifies the project.
- Always start from `main`, whatever branch is checked out: `git switch main` before running `setup` and `verify`, then create the branch with `git switch -c issue-<number> main`. If `issue-<number>` already exists, stop and ask the user.
- Run `setup` if the project isn't set up yet (for example, `node_modules` is missing), then `verify`. If it fails before you have changed anything, stop and report it. Don't fix unrelated problems.

## 3. Plan

- Create `.verification/issue-<number>/`.
- Before writing any code or tests, write `.verification/issue-<number>/plan.md`.
- Start with a **Decisions** section: each of those questions, the answer, and who decided it. Never record a choice as the user's if you didn't ask.
- Add a table with one row per acceptance criterion and the columns **Criterion**, **How it's met** (files and approach) and **Proof** (test file, test name and evidence type).
- Every criterion about something the user sees or does gets a browser (e2e) test, besides any unit or component tests. If it has a success and a failure outcome, test both.
- Give each non-functional requirement (for example, no network requests, no new dependencies) its own row in the table, with its proof.
- Add a **Not provable by tests** section after the table: what can't be proved by a test and how else it will be checked, or "nothing".
- Don't rewrite the plan to match the result. If the approach changes, add a **Changes to the plan** section and say what changed and why.
- Next to it, also before any code or tests, write `.verification/issue-<number>/tasks.md`: a short checklist (`- [ ] task`) of the steps that carry out the plan, tests included.
- While working, tick a task (`- [x]`) as soon as it's done, before starting the next one. Don't tick them all at the end. Leave an unfinished task unticked and say why next to it.

## 4. Implement

- Make the smallest change that meets the acceptance criteria. Follow the existing code style.
- Add tests for every criterion that can be tested automatically, where and how `AGENTS.md` says tests live.
- Don't delete, skip or weaken existing tests.

## 5. Verify

- Run the adapter's `verify` command with its output saved: `<verify> > .verification/issue-<number>/verify.log 2>&1`. Read the result.
- If it fails, fix the problem and run it again. If it still fails after three attempts, stop and report what is failing.
- Print how many token were spend during verification step

## 6. Write the evidence

Write `.verification/issue-<number>/report.md` with:

- the issue title and link
- a table with one row per acceptance criterion and the columns **Criterion**, **Result**, **Evidence type** and **Evidence**
  - **Result** is `Met`, `Not met` or `Not verified`
  - **Evidence type** is `test`, `runtime` or `static`, as described in `AGENTS.md`
  - `Met` needs evidence from this session, such as a test name and file, or a line from `verify.log`; otherwise use `Not verified`
- the files you changed
- how the result differs from `plan.md`, or that it doesn't
- the commands you ran
- anything you couldn't verify, and why

## 7. Commit and report

- Commit the change, the tests and the evidence on the branch with the message `Deliver #<number>: <issue title>`.
- Don't push or open a pull request unless the user asks you to.
- Reply with a short summary, the acceptance-criteria table, and the path to the report.
