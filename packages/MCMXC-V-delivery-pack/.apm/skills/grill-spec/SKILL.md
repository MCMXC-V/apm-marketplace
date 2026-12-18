---
name: grill-spec
description: Grill a spec issue before it is built. Reads the issue, asks the user one question at a time about gaps against AGENTS.md and the code, about what specs usually miss, and about its [NEEDS CLARIFICATION]; then, on the user's yes, edits the issue with the user's answers, adds the `grilled` label and leaves a review comment. Use when the user runs /grill-spec <issue-number>.
argument-hint: <issue-number>
---

# /grill-spec

Issue to grill: `$ARGUMENTS`

You are stress-testing one GitHub issue that is the spec for a feature. You ask questions; the user decides. You never plan or write the build, and you never put your own ideas into the spec: every change comes from an answer the user gave.

## 1. Read the issue and the project

- If no issue number was given, ask for one and stop.
- Read the issue with `gh issue view <number> --json number,title,body,url,labels`. If `gh` is missing or not signed in, ask the user to paste the issue text and stop editing steps (you can still ask questions).
- Read `AGENTS.md` and look through the code the issue touches (`src/`, `tests/`), so questions rest on what is really there.
- Keep a private list of the issue's parts (Why, user story, example, requirements, criteria, edge cases, `[NEEDS CLARIFICATION]`, proof notes, out of scope). You will need it to say which part each change touches.
- Start by telling the user, in two lines, what you read and that you will ask one question at a time. Then ask the first question.

## 2. Ask, one question at a time

Rules for every question:

- Ask exactly one question per message, then wait for the answer. Never list several questions.
- Quote or name the part of the spec it is about, and say in one short sentence why it matters.
- Where you can, offer 2 to 3 short answer options with your recommendation first, but let the user answer freely. A recommendation is not a change: nothing goes into the spec until the user has chosen.
- Keep a log: for each question, the part of the spec it is about, the answer, and whether it changed the spec.
- If an answer shows the spec is fine as it is, record that as "no change" and move on. Don't push.
- Stop when you have no question left that you could not answer by reading the spec, `AGENTS.md` and the code. Don't pad.

Work through three kinds of question, in this order.

### A. Against `AGENTS.md` and the code

- Names that don't exist: components, files, functions, labels, destinations or fields the spec mentions that aren't in the code.
- Behaviour the app already has, or that the spec contradicts (for example a control that exists, a message in the `role="status"` live region, what a reload restores).
- States the spec forgot, given how the app works (for example storage that fails or is corrupt, unknown IDs in a saved trip).
- Evidence the project can't produce: criteria whose proof needs something `AGENTS.md` doesn't offer (test, runtime observation or static check).
- Never plan the build: no file lists, no design, no "you could implement it by".

### B. What specs usually miss

Check the spec against each of these, and ask only where it is silent or unclear:

- empty, one, and all items;
- after a reset, and after a reload;
- failures (storage unavailable, bad data);
- criteria that can be read two ways;
- every new thing the user sees: where exactly it appears, and whether it shows when there is nothing to show;
- every non-functional requirement (for example a screen width): the criterion that checks it, and what counts as passing;
- any criterion a check could pass while the feature is broken. Such a criterion needs a proof note saying what the proof must show (for example: the reload itself, in a real browser, because a test of the save function alone can pass while the page never reads the data back). Ask the user what the proof must show; don't write it yourself.
- Don't name evidence types in the spec: the delivery pack picks them by the default rule.

### C. The `[NEEDS CLARIFICATION]`

- If the spec answers a `[NEEDS CLARIFICATION]` itself (for example, the answer is already in a requirement or criterion), tell the user where, and ask whether to remove the question or whether the spec contradicts it.
- Leave exactly one `[NEEDS CLARIFICATION]` in the spec, open and unanswered. Check that it is a real question for the person delivering the feature (something they must decide or find out), not something you or the spec can answer, and not a to-do. If it isn't, ask the user what the real open question is.
- Never answer the remaining question yourself, and never remove it.

## 3. Show the result and ask

When the questions run out:

- Show the updated spec in full, with the changes the user's answers produce, and under it a list of what changed: for each change, the part of the spec it touches, what was added, removed or reworded, and the question that led to it.
- List the questions that changed nothing.
- Make no change that isn't traceable to an answer. If a change comes from your own idea, drop it.
- Ask one question: whether to apply this to the issue. Do nothing to the issue until the user says yes. If the user asks for corrections, make them, show the result again and ask again.

## 4. Apply, on the user's yes

- Write the updated spec text to the issue: `gh issue edit <number> --body-file -`, passing the full new body on standard input. GitHub keeps the original in the edit history, so don't copy it anywhere.
- Create the label first, so it exists: `gh label create grilled --force`. Then add it: `gh issue edit <number> --add-label grilled`.
- Post one comment for Friday's review with `gh issue comment <number> --body-file -`:
  - **Changes**: each change, under the part of the spec it changed, with the question that led to it and the user's answer.
  - **Questions that changed nothing**: each one, with the answer.
  - Say the original is in the issue's edit history.
- If there were no changes, still add the label and post the comment, saying nothing changed.
- Never push, branch, commit or change any file in the repository.

## 5. Report

Reply briefly: the issue link, how many questions were asked, how many changed the spec, and that the label and the comment are in place. If any step failed (for example `gh` errors), say which and what is not done.
