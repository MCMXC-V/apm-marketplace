# Four-week curriculum

![The four-week voyage: set sail from Setup Harbour, then hop from First Landing to Proof Point, Guardrail Reef and Demo Day Cove](images/voyage.svg)

The Cyprus AI Upskilling Program - Agentic Software Delivery runs over four weeks. There's no separate foundation phase: **you deliver a real issue in week 1**, and learn agents, skills and APM by using them. The [skills list](#skills-to-pick-up-along-the-way) at the end tells you what to read, and when.

| Week | Theme | You finish with |
| --- | --- | --- |
| ⚓ Before week 1 | Ready to start | Every box on the [checklist](#before-week-1-ready-to-start) ticked |
| 🏝️ 1 | First delivery | The basic pack delivering your issue, and your own pack following the process stages |
| 📜 2 | The evidence contract | Every criterion with typed evidence, a report, ledger and verify log, your first Reflection, your pack's pull request and a baseline grade |
| 🛡️ 3 | Guards and efficiency | All the required evidence, a Python check, a token comparison, evals, a pack review with a partner and the mystery-issue test |
| 🎉 4 | Level up and show off | A bigger pack improvement, stretch goals, a final grade and a demo |

## What you'll be able to do

By the end, you'll be able to:

- turn a written spec into a plan, tests and a working change with a coding agent, and prove each acceptance criterion with evidence someone else can check
- write and package agent instructions (skills, agents and hooks) that a team can install and reuse
- decide what belongs in deterministic code and what needs the model, and enforce rules with scripts and hooks
- measure and reduce an agent's token use, time and the human interventions it needs
- run your pack from a script, without the chat window, and evaluate it on more than one issue

## Before week 1: Ready to start

Tick every box before the first session, so week 1 is spent delivering, not installing. Stuck? Bring it to the setup drop-in.

Once Claude Code is installed, the [setup prompt](setup-prompt.md) can tick the rest of these for you: it checks each tool, asks before it installs anything, and ends with a table of what's done.

- [ ] **Claude Code** installed and signed in: `claude --version` works and `claude` opens a session. Ask your facilitator how you get access.
- [ ] **GitHub CLI** signed in: `gh auth status` says you're logged in.
- [ ] **APM CLI 0.39.3**: `apm --version`.
- [ ] **Git** and **Python 3**.
- [ ] **The stack's toolchain.** For island-hopper that's Node.js 26.13.1, then `npm ci` and `npx playwright install chromium` in your fork (the `setup` line in its `AGENTS.md`).
- [ ] **Both forks**, cloned side by side:

  ```text
  course/
    apm-marketplace/   your fork of this repository
    island-hopper/     your fork of island-hopper
  ```

- [ ] **Your issue:** Issues turned on in your island-hopper fork, the starter issue (#1) copied into it, and `gh repo set-default <github-user>/island-hopper` run in its folder. `gh issue view 1` shows **your** copy.
- [ ] **The app works:** `npm run verify` passes, and `npm run dev` opens the app in your browser.

## Week 1: First delivery

**Goal:** deliver a real issue on day one, learn to see what an agent actually does, and make the pack your own, one change at a time.

The week is about eight hours, including Monday's session.

| Block | Time | What you do |
| --- | --- | --- |
| A. Observe | 1 hour | Run the basic pack and write a run review of what it did |
| B. Audit | 45 minutes | Check two of its claims, and try to break each one |
| C. Control run | 30 minutes | Deliver the issue with a plain prompt and no pack, and compare |
| D. Make it yours | 2 hours | Teach your own pack to ask and to plan, one change per run |
| E. Run it twice | 45 minutes | Run the same version twice and compare the plans |

Each block below says where to work, the steps, what to write in your notes, and how you know you're done. Your notes live in `NOTES.md` in your pack's folder. The basic pack comes with a [blank one](../packages/basic-delivery-pack/NOTES.md), with a section for each block, so your copy has it too.

📤 marks a step where you keep work as evidence: a branch or commit you push to your fork. The branch it goes to is named next to it. Don't skip it: it's what your facilitator checks.

#### What you push this week

By 4pm Friday, your forks should have these five branches. The automated check reads them, and nothing else.

| Branch | Fork | Block | What's on it | What the check looks for |
| --- | --- | --- | --- | --- |
| `baseline-basic` | island-hopper | B | The basic pack's run of your issue, as the pack committed it | The code, the tests and `.verification/issue-<n>/report.md` |
| `plain-prompt` | island-hopper | C | The same issue, from a plain prompt with no pack | What the plain run changed, committed by you |
| `main` | apm-marketplace | D | Your pack, `packages/<github-user>-delivery-pack`, with its `NOTES.md` | Your pack's name and version in `apm.yml`, the ask and plan stages in `SKILL.md`, and every section of `NOTES.md` filled in, with at least three change-log rows |
| `own-pack-run-1` | island-hopper | E | Your pack's last block D run, delivering your issue | The code, the tests, and `plan.md` and `tasks.md` in `.verification/issue-<n>/` |
| `own-pack-run-2` | island-hopper | E | The same version of your pack, run again on the same issue | A second `plan.md`, to compare with run 1's |

Your island-hopper `main` stays as it is: never merge a run into it, so every run starts from the same place.

Unless a step says otherwise, run commands in your **island-hopper fork's folder**, and run the agent in the Claude app's **Code** tab with that folder open and **Worktree off** (or run `claude` in a terminal there). Packs install into `.claude/`, which git ignores, so a new worktree wouldn't have them.

### A. Observe (1 hour)

1. **Check the start.** `git switch main`, then `git status` (nothing to commit) and `gh issue view <n>` (your copy of the starter issue).
2. **Install the basic pack** (README, step 1):

   ```sh
   apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace
   apm install basic-delivery-pack@apm-marketplace --target claude
   ```

3. **Make your pack's folder now:** it comes with a blank `NOTES.md` for your notes. In your **apm-marketplace fork**, on `main` (README, step 2):

   ```sh
   cp -r packages/basic-delivery-pack packages/<github-user>-delivery-pack
   ```

   In the new folder's `apm.yml`, set `name` to `<github-user>-delivery-pack` and `version` to `0.1.0`.
4. **Run it.** Note the time, start a **new session**, and run `/deliver-item <n>`. Answer its questions and approve the permission prompts you're happy with. Count each time you **step in**: every message you type, and every prompt you refuse.
5. **Before you close the session:** note the time, run `/usage` and copy the token count under **Session**. Then ask it: *"List every decision you made that the issue didn't specify, and every assumption."*

**Write in `NOTES.md`:** section A: the numbers, and a line or two for each question.

**Done when:** the baseline numbers are filled in, and each of the four questions has at least one concrete example from the run.

### B. Audit (45 minutes)

1. **See what it did:** `git log --stat main..HEAD`, and read `.verification/issue-<n>/report.md`.
2. **See for yourself:** run `npm run verify`, then `npm run dev` and try the postcard in the browser.
3. **Check two claims.** Pick two criteria the report marks `Met`. For each, open the test or log line it cites, and check that it tests what the criterion says, not just something nearby.
4. **Try to break each one.** Change the app so that criterion is no longer true, but everything still builds. Then run `npm run verify`. If no test fails, that `Met` was never proven. If one does, the test can at least tell the difference, but the agent wrote both the test and the code from its own reading of the spec, so step 3 still matters: does the test check what the criterion says? Put the app back with `git restore .`.

   Removing the **Write my postcard** button is the obvious break, and it usually fails plenty of tests. Try a subtler one too: a criterion has several parts ("a keyboard only, or a 320 px wide screen"), so break just one of them.
5. 📤 **Keep the run as your baseline** (branch `baseline-basic`):

   ```sh
   git switch main
   git branch -m issue-<n> baseline-basic
   git push -u origin baseline-basic
   ```

   Don't merge it. `main` stays as it is, so every run starts from the same place.

**Write in `NOTES.md`:** section B: one row per claim.

**Done when:** both rows are filled in, and you've said whether each `Met` holds up.

### C. Control run (30 minutes)

1. **Remove the basic pack:** `apm uninstall basic-delivery-pack@apm-marketplace`. Its skill matches the prompt below, so Claude would use it otherwise.
2. **Make a branch:** `git switch -c plain-prompt`.
3. **Run it.** Note the time, start a **new session**, and ask only: *"Implement GitHub issue <n> in this repository."* Answer its questions as you did in block A. Before you close the session, note the time and run `/usage`.
4. 📤 **Keep what it left** (branch `plain-prompt`): `git add -A`, then `git commit -m "Plain prompt run"`, then `git push -u origin plain-prompt` and `git switch main`.
5. **Compare** with `baseline-basic` (`git diff baseline-basic plain-prompt --stat` shows what differs). Did it check that `verify` passed before it started? Did it write tests for every criterion? Did it leave any proof you could check? Which run was cheaper, in tokens and time?

**Write in `NOTES.md`:** section C: the numbers, and what the basic pack added.

**Done when:** you can say, in a sentence or two, what the basic pack added over a plain prompt, and what it cost.

### D. Make it yours (2 hours)

**Where:** edit your pack in your **apm-marketplace fork**. Run it in your island-hopper fork, as before. Read [Writing your pack](writing-your-pack.md) first: it shows how to word each of these changes.

1. **Install your pack from its folder** (README, step 3). If you skipped block C, uninstall the basic pack first.

   ```sh
   apm install ../apm-marketplace/packages/<github-user>-delivery-pack --target claude
   ```

2. **Make these changes, one per run, in this order:**
   1. Restate the goal of the issue in one sentence, then list the requirements and the acceptance criteria.
   2. Ask about the `[NEEDS CLARIFICATION]` item, and **end the turn** until you answer.

      The basic pack may already have asked: the starter issue says "A good pack spots this and asks before deciding", and the agent reads that. To test your pack, not the issue, delete that sentence from your copy of the issue on GitHub before this run. Your pack should still ask, and wait.
   3. Write `plan.md` in `.verification/issue-<n>/` before any code: for each criterion, how it's met and the test that will prove it.
   4. Write `tasks.md` next to it, as a short checklist, and tick tasks off while working.
3. **For each change,** run the loop:
   1. Edit your pack's `SKILL.md`. After the first change (`0.1.0`), bump the patch version in its `apm.yml`: `0.1.1`, `0.1.2` and so on.
   2. Reinstall with the same `apm install` line.
   3. Delete the last run's branch (`git branch -D issue-<n>`), or rename it to keep it. Your pack can't create the branch while it exists.
   4. Start a **new session**. Claude Code loads skills when a session starts, so an old session runs the old pack.
   5. Run `/deliver-item <n>`, and check in the session itself whether the change did what you expected. The agent's closing summary is a claim, not proof.
4. **When a change doesn't work,** reword it and run again: that's a new row and a new version, not a failure.
5. 📤 **Push your pack by 4pm Friday** (branch `main`), so the facilitator's check can see it. In your apm-marketplace fork:

   ```sh
   git add packages/<github-user>-delivery-pack
   git commit -m "<github-user>-delivery-pack <version>"
   git push
   ```

You don't need to tell your pack island-hopper's commands. Its `CLAUDE.md` loads `AGENTS.md` into every session, so your pack can just say "run the project's verify command" and the agent knows which one.

**Write in `NOTES.md`:** section D: one change-log row per run.

**Done when:** one run of your pack asks the clarifying question and waits for your answer, even with the hint removed from the issue, writes `plan.md` and `tasks.md` before it changes any code, and delivers the issue. Your pack, with `NOTES.md`, is pushed to your fork's `main`.

### E. Run it twice (45 minutes)

1. **Keep your last run as the first of the two.** Pick a block D run that meets block D's **Done when**. Without changing your pack, rename its branch: `git branch -m issue-<n> own-pack-run-1`.
2. **Run it again** in a new session, with the same version, giving the same answer to its question.
3. **Compare the plans:** `git diff own-pack-run-1 issue-<n> -- .verification/issue-<n>/plan.md`. Look for differences that matter: a criterion with a different test, or none; different files changed; a different answer to the clarification question. Ignore wording.
4. **Pick the biggest difference,** and write the rule that would have stopped it. Make that your next change in block D's loop.
5. 📤 **Keep both runs** (branches `own-pack-run-1` and `own-pack-run-2`):

   ```sh
   git switch main
   git branch -m issue-<n> own-pack-run-2
   git push -u origin own-pack-run-1 own-pack-run-2
   ```

Token use and time vary between runs too: note both runs' numbers, so you know how much a difference has to be before it means anything.

**Write in `NOTES.md`:** section E: what differed, and the rule you'll add.

**Done when:** you've named one difference that matters, turned it into a change-log row, and pushed both runs.

### Sessions

- **Monday:** a setup check, a demo of the basic pack and of the change loop, and everyone starts block A.
- **Wednesday:** an open drop-in meeting with your facilitator. Join to go through anything you're stuck on or don't understand, or just to talk it over. It's optional: come with whatever you have.
- **Friday, 4pm:** your facilitator runs an automated check on your forks against the checkpoint below, and sends you feedback on anything that doesn't look quite right, so you can put it right before next week. The check sees only what's pushed, so push by then.

### Checkpoint

- Your own pack has delivered your issue, asked the clarifying question and waited for the answer, and left a plan and tasks written before the code.
- 📤 All five branches in [What you push this week](#what-you-push-this-week) are pushed: `baseline-basic`, `plain-prompt`, `own-pack-run-1` and `own-pack-run-2` in island-hopper, and your pack, with `NOTES.md`, on apm-marketplace's `main`.
- `NOTES.md` has a run review and baseline numbers for the basic pack's run, and a change log with at least three changes and what each one did.
- `NOTES.md` says what a pack adds over a plain prompt, with your control run as the evidence.
- You can explain, in two minutes, what a skill, a pack and a marketplace are, and what the project's `AGENTS.md` tells the agent. The automated check can't see this one, so check it yourself, and bring it to Wednesday's drop-in if you're unsure.

## Week 2: The evidence contract

**Goal:** make every claim your pack makes provable, in a way that doesn't depend on the stack.

**Do**
1. Read the **Required** section of [Improving your pack](improving-your-pack.md#required-the-evidence-every-pack-must-leave).
2. Add the first required evidence: run details in the report (including token use from `/usage`, under **Session**, and the [implementation commit SHA](improving-your-pack.md#which-commit-sha)), a criteria table where every row has a result, an **evidence type** and the evidence itself, a ledger written as it goes, and a committed `verify.log` from the verify command in `AGENTS.md`.
3. Add the required rules from [Improving your pack](improving-your-pack.md#required-rules).
4. Deliver your issue with it, push the delivery branch, and raise your first Reflection issue.
5. Open your pack's pull request (README, step 6). It's the only one you open: it stays open for the rest of the course, and each new version you push updates it. Then ask for a baseline grade (README, step 7). Expect a low score: runtime evidence, the transcript and badges come later.

**Checkpoint:** your delivery branch has `report.md`, `ledger.md` and `verify.log` committed, every criterion has a typed piece of evidence, there's no `Met` without evidence, and your pack's pull request is open. Keep the token use: it's your baseline for week 3.

## Week 3: Guards and efficiency

**Goal:** finish the required evidence, move rules out of the prompt and into code, spend fewer tokens, and find out how your pack does on issues it wasn't built for.

**Do**
1. Add the rest of the required evidence: **runtime observations** as `AGENTS.md` describes them (for island-hopper, screenshots and a video of the feature in the running app, recorded with `npm run evidence`), and `transcript.md`. The agent can't save its own transcript, so after the run, use `/export` to save it to `.verification/issue-<n>/transcript.md`. Read it before you commit it: your fork is public, so remove any secrets, tokens or private paths.
2. Add at least one Python check to your pack. The [evidence hook example](examples/evidence-hook/) is a good start: it reads `AGENTS.md` and checks the evidence was committed.
3. Make one efficiency change, such as a smaller model for simple steps, quieter command output, or a subagent for running tests. Run the issue again and compare tokens, time and interventions with your week 2 run. Token use varies between runs, so run each version at least twice before you trust a difference.
4. **Build a small eval set.** Write two or three small practice issues of your own in your island-hopper fork, in the same spec style as the starter issue. Run your pack on each, and record in a table which criteria it met, its tokens and its time. Put the table in your Reflection issue or your pack's README, so the grader can find it. Re-run the set after each change to the pack and add the new results: the 📈 Eval Runner badge needs at least two runs.
5. **Review a partner's pack.** Install your partner's pack from their fork ([README, step 3](../README.md#step-3-install-it-while-you-work-on-it)) and deliver one of your practice issues with it. Then check its evidence as a grader would: does every `Met` hold up? Swap findings, and fix what they found in yours.
6. Take the **mystery-issue test**: your facilitator posts a new spec in island-hopper at the start of the week. Copy it into your fork, and see if your pack delivers it without changes. Note what broke.

**Checkpoint:** a Reflection issue comparing your week 2 and week 3 versions with numbers, your eval results, and what the mystery issue showed.

## Week 4: Level up and show off

**Goal:** fix what the mystery issue found, build something new, get graded, and share what you learned.

**Do**
1. Fix in the pack whatever went wrong on the mystery issue, run it again, and re-run your eval set.
2. **Make one bigger improvement** from [Automate your pack](improving-your-pack.md#-automate-your-pack): run your pack headless from a script (🤖 Headless), or give it a tool through an MCP server you write (🔌 Tool Maker).
3. Pick at least three more [stretch goals](improving-your-pack.md#stretch-goals): for example splitting the pack into skills, a reviewer agent, labelled screenshots and video, an evidence gallery, `report.json`, an accessibility scan, or trying it on another repository you know.
4. Bump your pack's version, push it to your pull request, push the delivery branch, and ask for your final grade. Grade it on the mystery issue's delivery if you can: it shows your pack works on something it wasn't built for.
5. **Demo day:** 10 to 15 minutes each. Show one run, one thing that went wrong and how you fixed it in the pack, your eval results, your bigger improvement, and your grade.

**Checkpoint:** your final version is pushed to your pull request and you've asked for a grade. Once the grade is merged, your pack's newest score shows on the [leaderboard](../LEADERBOARD.md).

## Skills to pick up along the way

Read each one when you reach the moment in the first column, not before. Starred links are the short ones to start with. More in [Resources](resources.md).

| When | Skill | Read |
| --- | --- | --- |
| Before your first run | What a skill is, and how `/deliver-item` runs | ⭐ Claude Code [overview](https://code.claude.com/docs/en/overview) and [skills](https://code.claude.com/docs/en/skills) |
| Copying the basic pack | Packs, marketplaces and `apm install` | ⭐ [APM documentation](https://microsoft.github.io/apm/), [installing from marketplaces](https://microsoft.github.io/apm/consumer/installing-from-marketplaces/) |
| Writing `plan.md` and `tasks.md` | Spec-driven development | ⭐ [GitHub Spec Kit](https://github.com/github/spec-kit) |
| The agent ignores an instruction | Writing instructions agents follow | ⭐ [Writing your pack](writing-your-pack.md), [prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview), [building effective agents](https://www.anthropic.com/engineering/building-effective-agents) |
| Making your pack read `AGENTS.md` | Project context and memory | [Claude Code memory](https://code.claude.com/docs/en/memory), island-hopper's [`AGENTS.md`](https://github.com/calum-tomeny-epam/island-hopper/blob/main/AGENTS.md) |
| Writing tests first | Testing what users see | ⭐ [Testing Library principles](https://testing-library.com/docs/guiding-principles), [Vitest](https://vitest.dev/guide/), [Playwright](https://playwright.dev/docs/intro) |
| Building the report | The evidence contract | ⭐ [Improving your pack: Required](improving-your-pack.md#required-the-evidence-every-pack-must-leave) |
| A rule keeps getting skipped | Scripts and hooks | ⭐ [Deterministic code vs AI judgement](deterministic-vs-ai.md), [Claude Code hooks](https://code.claude.com/docs/en/hooks) |
| Runs get slow or expensive | Tokens, models and subagents | ⭐ [Tokens, cost and choosing models](tokens-and-models.md), [costs](https://code.claude.com/docs/en/costs), [subagents](https://code.claude.com/docs/en/sub-agents) |
| Building your eval set | Evaluating agents | ⭐ [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), [Stretch goals: Measure and grow](improving-your-pack.md#-measure-and-grow) |
| Running your pack from a script | Headless runs | ⭐ [Run Claude Code programmatically](https://code.claude.com/docs/en/headless) |
| Giving your pack a tool | MCP servers | ⭐ [Claude Code and MCP](https://code.claude.com/docs/en/mcp), [build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) |
| Choosing stretch goals | Reviewer agents, accessibility, mutation testing | [Stretch goals](improving-your-pack.md#stretch-goals) |
| Before asking for a grade | How you'll be scored | [How grading works](../grades/README.md), [rubric](../.claude/skills/grade-pack/rubric.md) |

## For facilitators

- **Setup:** send the ready-to-start checklist a few days before week 1, and offer a drop-in session for anyone who gets stuck. Installing tools can take a whole session for some people.
- **Weekly rhythm:** Monday's session sets the week's theme and goal. Wednesday is an open drop-in for anyone stuck or with questions. At 4pm on Friday, run the automated check on everyone's forks against the week's checkpoint, and send each person feedback on anything that doesn't look right, so they can align before the next week.
- **Pairing:** pair people at the start of week 3 for the pack review, and keep the pairs for swapping reviewer agents in week 4.
- **Mystery issue:** post a small new spec at the start of week 3. Keep it the same size and style as the starter issue, and keep it out of sight until then, so packs can't be tuned to it.
- **Grading:** grade at the end of week 2 and again at the end of week 4. The week 2 grade is a baseline: runtime evidence, the transcript and the stretch badges come later, so expect low scores and say so. Each new pack version can be graded, so people can see their progress.
- **Staffed mid-course?** Bench engineers may join a project before the end. Whatever they've finished stays useful: their pack's pull request, its latest grade and their reflections show what they can do. Grade their latest version before they go, if you can.
- **End of the course:** merge each participant's pull request, then list the finished packs in the marketplace in one commit ([README, step 6](../README.md#step-6-share-your-pack)), so they can be installed by name afterwards.
- **Prizes, if you like:** top of the leaderboard, Most Improved (week 2 grade to week 4 grade), Thriftiest (best result with the fewest tokens) and Best Reflection.
