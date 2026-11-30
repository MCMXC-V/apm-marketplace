# Four-week curriculum

The Cyprus AI Upskilling Program runs over four weeks, at about 3 to 5 hours a week. Each week has a goal, something to read, something to build, and a checkpoint. Links are in [Resources](resources.md).

| Week | Theme | You finish with |
| --- | --- | --- |
| 1 | Foundations: agents, skills and APM | The basic pack delivering your issue |
| 2 | Specs and proof | Your own pack leaving all the required evidence |
| 3 | Deterministic guards and efficiency | Python checks or hooks, and measured token use |
| 4 | Level up and show off | Stretch goals, a grade and a demo |

## Week 1: Foundations

**Goal:** understand the pieces and see the whole loop work once.

**Learn**
- Read the [island-hopper README](https://github.com/calum-tomeny-epam/island-hopper#readme) and the [apm-marketplace README](../README.md).
- Read the Claude Code [overview](https://code.claude.com/docs/en/overview) and [skills](https://code.claude.com/docs/en/skills) pages, and the [APM documentation](https://microsoft.github.io/apm/) home page.

**Do**
1. Fork island-hopper, turn on Issues, and run the app (`npm run dev`).
2. Copy the starter issue (#1) into your fork.
3. Install `basic-delivery-pack` and run `/deliver-item <your-issue>`.
4. Read what it produced: the branch, the tests, `.verification/issue-<n>/report.md`. Run `npm run verify` yourself.
5. Throw that branch away. It was a test drive.

**Checkpoint:** you can explain, in two minutes, what a skill, a pack and a marketplace are, and how `apm install` connects them.

## Week 2: Specs and proof

**Goal:** a pack of your own that follows spec-driven development and proves its work.

**Learn**
- [Spec Kit](https://github.com/github/spec-kit): spec, then plan, then tasks, then code.
- [Improving your pack](improving-your-pack.md): read the **Required** section closely.
- [Prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview).

**Do**
1. Copy the basic pack to `packages/<github-user>-delivery-pack` and register it (README, step 2).
2. Make it follow the spec: write `plan.md` and `tasks.md` before any code, and **ask** about the `[NEEDS CLARIFICATION]` item.
3. Add everything required: run details in the report, a ledger written as it goes, a committed `verify.log`, screenshots, and your saved transcript.
4. Deliver your issue with it, then raise your first Reflection issue.

**Checkpoint:** your delivery branch has every required evidence file committed, and the report has no "Met" without evidence.

## Week 3: Deterministic guards and efficiency

**Goal:** move rules out of the prompt and into code, and spend fewer tokens.

**Learn**
- [Deterministic code vs AI judgement](deterministic-vs-ai.md)
- [Tokens, cost and choosing models](tokens-and-models.md)
- The Claude Code [hooks](https://code.claude.com/docs/en/hooks) and [costs](https://code.claude.com/docs/en/costs) pages.

**Do**
1. Add at least one Python check to your pack. The [evidence hook example](examples/evidence-hook/) is a good start.
2. Note the session's token use with `/usage`, and record it in your report.
3. Make one efficiency change, such as a smaller model for simple steps, quieter command output, or a subagent for running tests. Run the issue again and compare tokens, time and interventions.
4. Split your pack into two or more skills if you haven't yet.

**Checkpoint:** a Reflection issue comparing two versions of your pack, with numbers.

## Week 4: Level up and show off

**Goal:** polish, get graded, and share what you learned.

**Learn**
- The **Stretch goals** in [Improving your pack](improving-your-pack.md).
- [How grading works](../grades/README.md) and the [rubric](../.claude/skills/grade-pack/rubric.md).

**Do**
1. Pick two or three stretch goals: for example tests first, a reviewer agent, `report.json`, an accessibility scan, or evals.
2. Try the **mystery-issue test**: write a small new spec of your own and see if your pack delivers it without changes.
3. Open a pull request to add your pack to the marketplace, and ask for a grade.
4. **Demo day:** 5 minutes each. Show one run, one thing that went wrong and how you fixed it in the pack, and your leaderboard rank.

**Checkpoint:** your pack is merged, graded and on the [leaderboard](../LEADERBOARD.md).

## For facilitators

- **Weekly session (about 1 hour):** 15 minutes on the week's theme, 30 minutes of hands-on help, 15 minutes of show-and-tell of reflections.
- **Pairing:** pair people for the week 3 efficiency change, and swap reviewer agents in week 4.
- **Grading:** grade at the end of week 2 (to check the required evidence) and again at the end of week 4. Each new pack version can be graded, so people can see their progress.
- **Prizes, if you like:** top of the leaderboard, Most Improved (week 2 grade to week 4 grade), Thriftiest (best result with the fewest tokens) and Best Reflection.
