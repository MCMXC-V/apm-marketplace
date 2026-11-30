# Four-week curriculum

![The four-week voyage: set sail from Setup Harbour, then hop from Foundations Isle to Proof Point, Guardrail Reef and Demo Day Cove](images/voyage.svg)

The Cyprus AI Upskilling Program - Agentic Software Delivery runs over four weeks, with a short setup before it starts. Each week has a goal, something to read, something to build, and a checkpoint. Links are in [Resources](resources.md).

| Week | Theme | You finish with |
| --- | --- | --- |
| ⚓ Before week 1 | Setup | Your tools installed, both forks, and the app running |
| 🏝️ 1 | Foundations: agents, skills and APM | The basic pack delivering your issue, and your own pack with one change |
| 📜 2 | Specs and proof | A plan, tasks, report, ledger and `verify.log`, your first Reflection, your pack's pull request and a baseline grade |
| 🛡️ 3 | Full evidence, guards and efficiency | Screenshots, transcript, a Python check, a token comparison and the mystery-issue test |
| 🎉 4 | Level up and show off | Stretch goals, a final grade and a demo |

## Before week 1: Setup

**Goal:** everything installed, so week 1 is spent on agents, not installers.

**Do**
1. Install everything in [What you need](../README.md#what-you-need): APM CLI 0.36.1, Claude Code, the GitHub CLI (signed in with `gh auth login`), Git, Node.js 26.13.1 and Python 3.
2. Fork [island-hopper](https://github.com/calum-tomeny-epam/island-hopper), turn on Issues, and copy the starter issue (#1) into your fork.
3. Fork this repository, and clone both forks into the same folder:

   ```text
   course/
     apm-marketplace/   your fork of this repository
     island-hopper/     your fork of island-hopper
   ```

4. In your island-hopper folder, point `gh` at your fork, so your pack reads **your** copy of the issue: `gh repo set-default <github-user>/island-hopper`.
5. Still in island-hopper, run `npm ci` and `npx playwright install chromium`, then start the app with `npm run dev` and check `npm run verify` passes.

**Checkpoint:** `apm --version`, `claude --version` and `gh auth status` all work, `gh issue view 1` shows **your** copy of the starter issue, and the app opens in your browser.

## Week 1: Foundations

**Goal:** understand the pieces, see the whole loop work once, and see that changing a skill's text changes what the agent does.

**Learn**
- Read the [island-hopper README](https://github.com/calum-tomeny-epam/island-hopper#readme) and the [apm-marketplace README](../README.md).
- Read the Claude Code [overview](https://code.claude.com/docs/en/overview) and [skills](https://code.claude.com/docs/en/skills) pages, and the [APM documentation](https://microsoft.github.io/apm/) home page.

**Do**
1. Install `basic-delivery-pack` and run `/deliver-item <your-issue>` (README, step 1).
2. Read what it produced: the branch, the tests, `.verification/issue-<n>/report.md`. Run `npm run verify` yourself. Does the report match what you see?
3. Throw that branch away. It was a test drive.
4. Copy the basic pack to `packages/<github-user>-delivery-pack` and register it (README, step 2).
5. Make one small, visible change to its `SKILL.md`, such as adding a line to the report. Install it from your local folder (README, step 3), run it again in a new session, and check the change shows up.

**Checkpoint:** you can explain, in two minutes, what a skill, a pack and a marketplace are, and how `apm install` connects them. Your own pack installs and shows your change.

## Week 2: Specs and proof

**Goal:** make your pack follow spec-driven development and prove its work.

**Learn**
- [Spec Kit](https://github.com/github/spec-kit): spec, then plan, then tasks, then code. Read it for the idea. You don't need to install it.
- [Improving your pack](improving-your-pack.md): read the **Required** section closely.
- [Prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview).

**Do**
1. Make your pack follow the spec: write `plan.md` and `tasks.md` before any code, and **ask** about the `[NEEDS CLARIFICATION]` item.
2. Add the first required evidence: run details in the report (including token use from `/usage`), a criteria table with evidence for every `Met`, a ledger written as it goes, and a committed `verify.log`.
3. Add the required rules from [Improving your pack](improving-your-pack.md#required-rules).
4. Deliver your issue with it, push the delivery branch, and raise your first Reflection issue.
5. Open a pull request to add your pack to the marketplace (README, step 6), and ask for a baseline grade (README, step 7). Expect a low score: screenshots, the transcript and badges come later.

**Checkpoint:** your delivery branch has `report.md`, `ledger.md` and `verify.log` committed, the report has no `Met` without evidence, and your pack's pull request is open. Keep the token use: it's your baseline for week 3.

## Week 3: Full evidence, guards and efficiency

**Goal:** finish the required evidence, move rules out of the prompt and into code, spend fewer tokens, and try your pack on an issue it wasn't built for.

**Learn**
- [Deterministic code vs AI judgement](deterministic-vs-ai.md)
- [Tokens, cost and choosing models](tokens-and-models.md)
- The Claude Code [hooks](https://code.claude.com/docs/en/hooks) and [costs](https://code.claude.com/docs/en/costs) pages.

**Do**
1. Add the rest of the required evidence: screenshots of the feature in the running app, and `transcript.md`. The agent can't save its own transcript, so after the run, use `/export` to save it to `.verification/issue-<n>/transcript.md` and commit it yourself.
2. Add at least one Python check to your pack. The [evidence hook example](examples/evidence-hook/) is a good start: it checks the evidence you've just added was committed.
3. Make one efficiency change, such as a smaller model for simple steps, quieter command output, or a subagent for running tests. Run the issue again and compare tokens, time and interventions with your week 2 run. Token use varies between runs, so a small difference may be noise.
4. Try the **mystery-issue test**: write a small new spec of your own, in the same style as the starter issue, and see if your pack delivers it without changes. Note what broke.

**Checkpoint:** a Reflection issue comparing your week 2 and week 3 versions with numbers, and saying what the mystery issue showed.

## Week 4: Level up and show off

**Goal:** fix what the mystery issue found, polish, get graded, and share what you learned.

**Learn**
- The **Stretch goals** in [Improving your pack](improving-your-pack.md).
- [How grading works](../grades/README.md) and the [rubric](../.claude/skills/grade-pack/rubric.md).

**Do**
1. Fix in the pack whatever went wrong on the mystery issue, and run it again.
2. Pick two or three stretch goals: for example splitting the pack into skills, tests first, a reviewer agent, `report.json`, an accessibility scan, or evals.
3. Bump your pack's version, open a pull request for it, push the delivery branch, and ask for your final grade.
4. **Demo day:** 5 minutes each. Show one run, one thing that went wrong and how you fixed it in the pack, and your grade.

**Checkpoint:** your final version's pull request is open and you've asked for a grade. Once the grade is merged, your pack's newest score shows on the [leaderboard](../LEADERBOARD.md).

## For facilitators

- **Setup:** send out the setup steps a few days before week 1, and offer a drop-in session for anyone who gets stuck. Installing tools can take a whole session for some people.
- **Weekly session:** the week's theme, hands-on help, and show-and-tell of reflections.
- **Pairing:** pair people for the week 3 efficiency change, and swap reviewer agents in week 4.
- **Mystery issue:** for more surprise in week 3, post a small new spec as an issue in island-hopper at the start of the week, instead of people writing their own. Keep it the same size and style as the starter issue.
- **Grading:** grade at the end of week 2 and again at the end of week 4. The week 2 grade is a baseline: screenshots, the transcript and the stretch badges come later, so expect low scores and say so. Each new pack version can be graded, so people can see their progress.
- **Prizes, if you like:** top of the leaderboard, Most Improved (week 2 grade to week 4 grade), Thriftiest (best result with the fewest tokens) and Best Reflection.
