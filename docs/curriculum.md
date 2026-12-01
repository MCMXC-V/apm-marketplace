# Four-week curriculum

![The four-week voyage: set sail from Setup Harbour, then hop from First Landing to Proof Point, Guardrail Reef and Demo Day Cove](images/voyage.svg)

The Cyprus AI Upskilling Program - Agentic Software Delivery runs over four weeks. There's no separate foundation phase: **you deliver a real issue in week 1**, and learn agents, skills and APM by using them. The [skills list](#skills-to-pick-up-along-the-way) at the end tells you what to read, and when.

## Time

- **Before week 1:** setup, on your own time. It isn't part of the weekly hours.
- **Weeks 1 and 2: at least 8 hours a week**, including the weekly session. Each week's tasks are sized to fit in 8 hours.
- **Weeks 3 and 4: full-time.** This is where you go deeper: a second stack, evals, and building AI tooling of your own.

A full delivery run, plus reading what it produced, takes roughly 30 to 60 minutes, so plan for a few runs a week in weeks 1 and 2.

| Week | Time | Theme | You finish with |
| --- | --- | --- | --- |
| ⚓ Before week 1 | Your own time | Ready to start | Every box on the [checklist](#before-week-1-ready-to-start) ticked |
| 🏝️ 1 | 8+ hours | First delivery | The basic pack delivering your issue, and your own pack following the process stages |
| 📜 2 | 8+ hours | The evidence contract | Every criterion with typed evidence, a report, ledger and verify log, your first Reflection, your pack's pull request and a baseline grade |
| 🛡️ 3 | Full-time | Guards and efficiency | All the required evidence, a Python check, a token comparison, evals, a pack review with a partner and the mystery-issue test |
| 🎉 4 | Full-time | Level up and show off | An AI-engineering project, stretch goals, a final grade and a demo |

## What you'll be able to do

By the end, you'll be able to:

- turn a written spec into a plan, tests and a working change with a coding agent, and prove each acceptance criterion with evidence someone else can check
- write and package agent instructions (skills, agents and hooks) that a team can install and reuse
- decide what belongs in deterministic code and what needs the model, and enforce rules with scripts and hooks
- measure and reduce an agent's token use, time and the human interventions it needs
- run an agent outside the chat window, for example in CI, and evaluate it on more than one issue

## One idea to hold on to

A delivery pack has three layers ([details](improving-your-pack.md#three-layers-process-evidence-contract-stack-adapter)):

1. **Process:** the stages from issue to pull request. The same for every project.
2. **Evidence contract:** every acceptance criterion gets a result and evidence of a declared type: a **test**, a **runtime observation** or a **static check**. Also the same for every project.
3. **Stack adapter:** how that evidence is produced in one repository. island-hopper declares it in its [`AGENTS.md`](https://github.com/calum-tomeny-epam/island-hopper/blob/main/AGENTS.md).

Keep stack details in the adapter, not in your pack, and the same pack can deliver work on any repository.

## Before week 1: Ready to start

Tick every box before the first session, so week 1 is spent delivering, not installing. Stuck? Bring it to the setup drop-in.

- [ ] **Claude Code** installed and signed in: `claude --version` works and `claude` opens a session. Ask your facilitator how you get access.
- [ ] **GitHub CLI** signed in: `gh auth status` says you're logged in.
- [ ] **APM CLI 0.36.1**: `apm --version`.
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

**Goal:** deliver a real issue on day one, then make the pack your own.

**Do**
1. Install `basic-delivery-pack` and run `/deliver-item <your-issue>` (README, step 1). Watch what it does.
2. Read what it produced: the branch, the tests, `.verification/issue-<n>/report.md`. Run `npm run verify` yourself. Does the report match what you see? Then throw the branch away. It was a test drive.
3. Copy the basic pack to `packages/<github-user>-delivery-pack`, register it, and install it from your local folder (README, steps 2 and 3).
4. Give your pack the first **process** stages: restate the spec, **ask** about the `[NEEDS CLARIFICATION]` item, and write `plan.md` and `tasks.md` before any code. Run it again in a new session and check the change shows up.

**Checkpoint:** your own pack has delivered your issue, asked the clarifying question, and left a plan and tasks. You can explain, in two minutes, what a skill, a pack, a marketplace and a stack adapter are.

## Week 2: The evidence contract

**Goal:** make every claim your pack makes provable, in a way that doesn't depend on the stack.

**Do**
1. Read the **Required** section of [Improving your pack](improving-your-pack.md#required-the-evidence-every-pack-must-leave).
2. Add the first required evidence: run details in the report (including token use from `/usage`, under **Session**, and the [implementation commit SHA](improving-your-pack.md#which-commit-sha)), a criteria table where every row has a result, an **evidence type** and the evidence itself, a ledger written as it goes, and a committed `verify.log` from the adapter's verify command.
3. Add the required rules from [Improving your pack](improving-your-pack.md#required-rules).
4. Deliver your issue with it, push the delivery branch, and raise your first Reflection issue.
5. Open a pull request to add your pack to the marketplace (README, step 6), and ask for a baseline grade (README, step 7). Expect a low score: runtime evidence, the transcript and badges come later.

**Checkpoint:** your delivery branch has `report.md`, `ledger.md` and `verify.log` committed, every criterion has a typed piece of evidence, there's no `Met` without evidence, and your pack's pull request is open. Keep the token use: it's your baseline for week 3.

## Week 3: Guards and efficiency (full-time)

**Goal:** finish the required evidence, move rules out of the prompt and into code, spend fewer tokens, and find out how your pack does on issues it wasn't built for.

**Do**
1. Add the rest of the required evidence: **runtime observations** as the adapter declares them (for island-hopper, screenshots of the feature in the running app), and `transcript.md`. The agent can't save its own transcript, so after the run, use `/export` to save it to `.verification/issue-<n>/transcript.md`. Read it before you commit it: your fork is public, so remove any secrets, tokens or private paths.
2. Check your pack hard-codes nothing about island-hopper: the verify command and how to capture runtime evidence should come from `AGENTS.md`.
3. Add at least one Python check to your pack. The [evidence hook example](examples/evidence-hook/) is a good start: it reads the adapter and checks the evidence was committed.
4. Make one efficiency change, such as a smaller model for simple steps, quieter command output, or a subagent for running tests. Run the issue again and compare tokens, time and interventions with your week 2 run. Token use varies between runs, so run each version at least twice before you trust a difference.
5. **Build a small eval set.** Write two or three small practice issues of your own in your island-hopper fork, in the same spec style as the starter issue. Run your pack on each, and record in a table which criteria it met, its tokens and its time. Re-run the set after each change to the pack (the 📈 Eval Runner badge).
6. **Review a partner's pack.** Install your partner's pack in your fork and deliver one of your practice issues with it. Then check its evidence as a grader would: does every `Met` hold up? Swap findings, and fix what they found in yours.
7. Take the **mystery-issue test**: your facilitator posts a new spec at the start of the week, possibly in a different repository with its own `AGENTS.md`. Fork or copy it as your facilitator says, and see if your pack delivers it without changes. Note what broke.

**Checkpoint:** a Reflection issue comparing your week 2 and week 3 versions with numbers, your eval results, and what the mystery issue showed.

## Week 4: Level up and show off (full-time)

**Goal:** fix what the mystery issue found, build something new, get graded, and share what you learned.

**Do**
1. Fix in the pack whatever went wrong on the mystery issue, run it again, and re-run your eval set.
2. **Do one AI-engineering project** from the [stretch goals](improving-your-pack.md#-build-ai-engineering-skills): run your pack headless in CI, give it a tool through an MCP server you write, or make it work in a second agent such as GitHub Copilot.
3. Pick at least three more [stretch goals](improving-your-pack.md#stretch-goals): for example splitting the pack into skills, a reviewer agent, `report.json`, an accessibility scan, or writing an adapter for another repository you know.
4. Bump your pack's version, open a pull request for it, push the delivery branch, and ask for your final grade. Grade it on the mystery issue's delivery if you can: it shows your pack works on something it wasn't built for.
5. **Demo day:** 10 to 15 minutes each. Show one run, one thing that went wrong and how you fixed it in the pack, your eval results, your AI-engineering project, and your grade.

**Checkpoint:** your final version's pull request is open and you've asked for a grade. Once the grade is merged, your pack's newest score shows on the [leaderboard](../LEADERBOARD.md).

## Skills to pick up along the way

Read each one when you reach the moment in the first column, not before. Starred links are the short ones to start with. More in [Resources](resources.md).

| When | Skill | Read |
| --- | --- | --- |
| Before your first run | What a skill is, and how `/deliver-item` runs | ⭐ Claude Code [overview](https://code.claude.com/docs/en/overview) and [skills](https://code.claude.com/docs/en/skills) |
| Copying the basic pack | Packs, marketplaces and `apm install` | ⭐ [APM documentation](https://microsoft.github.io/apm/), [installing from marketplaces](https://microsoft.github.io/apm/consumer/installing-from-marketplaces/) |
| Writing `plan.md` and `tasks.md` | Spec-driven development | ⭐ [GitHub Spec Kit](https://github.com/github/spec-kit) |
| The agent ignores an instruction | Writing instructions agents follow | ⭐ [Prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview), [building effective agents](https://www.anthropic.com/engineering/building-effective-agents) |
| Making your pack read `AGENTS.md` | Project context and memory | [Claude Code memory](https://code.claude.com/docs/en/memory), island-hopper's [`AGENTS.md`](https://github.com/calum-tomeny-epam/island-hopper/blob/main/AGENTS.md) |
| Writing tests first | Testing what users see | ⭐ [Testing Library principles](https://testing-library.com/docs/guiding-principles), [Vitest](https://vitest.dev/guide/), [Playwright](https://playwright.dev/docs/intro) |
| Building the report | The evidence contract | ⭐ [Improving your pack: Required](improving-your-pack.md#required-the-evidence-every-pack-must-leave) |
| A rule keeps getting skipped | Scripts and hooks | ⭐ [Deterministic code vs AI judgement](deterministic-vs-ai.md), [Claude Code hooks](https://code.claude.com/docs/en/hooks) |
| Runs get slow or expensive | Tokens, models and subagents | ⭐ [Tokens, cost and choosing models](tokens-and-models.md), [costs](https://code.claude.com/docs/en/costs), [subagents](https://code.claude.com/docs/en/sub-agents) |
| Building your eval set | Evaluating agents | ⭐ [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), [Stretch goals: Measure and grow](improving-your-pack.md#-measure-and-grow) |
| Running your pack in CI | Headless agents and the Agent SDK | ⭐ [Run Claude Code programmatically](https://code.claude.com/docs/en/headless), [GitHub Actions](https://code.claude.com/docs/en/github-actions), [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) |
| Giving your pack a tool | MCP servers | ⭐ [Claude Code and MCP](https://code.claude.com/docs/en/mcp), [build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) |
| Choosing stretch goals | Reviewer agents, accessibility, mutation testing | [Stretch goals](improving-your-pack.md#stretch-goals) |
| Before asking for a grade | How you'll be scored | [How grading works](../grades/README.md), [rubric](../.claude/skills/grade-pack/rubric.md) |

## For facilitators

- **Setup:** send the ready-to-start checklist a few days before week 1, and offer a drop-in session for anyone who gets stuck. Installing tools can take a whole session for some people.
- **Time:** weeks 1 and 2 are at least 8 hours each, including the weekly session; weeks 3 and 4 are full-time. Keep weeks 1 and 2 to their task lists, so nobody starts the full-time weeks behind.
- **Weekly session:** the week's theme, hands-on help, and show-and-tell of reflections. In the full-time weeks, add a short daily check-in.
- **Pairing:** pair people at the start of week 3 for the pack review, and keep the pairs for swapping reviewer agents in week 4.
- **Mystery issue:** post a small new spec at the start of week 3. Keep it the same size and style as the starter issue, and keep it out of sight until then, so packs can't be tuned to it. Best of all, put it in a second practice repository on a different stack (for example a small Python or Java API) with its own `AGENTS.md` adapter: that's the real test of whether packs hard-code nothing.
- **Grading:** grade at the end of week 2 and again at the end of week 4. The week 2 grade is a baseline: runtime evidence, the transcript and the stretch badges come later, so expect low scores and say so. Each new pack version can be graded, so people can see their progress.
- **Staffed mid-course?** Bench engineers may join a project before the end. Whatever they've finished stays useful: their pack's pull request, its latest grade and their reflections show what they can do. Grade their latest version before they go, if you can.
- **Prizes, if you like:** top of the leaderboard, Most Improved (week 2 grade to week 4 grade), Thriftiest (best result with the fewest tokens) and Best Reflection.
