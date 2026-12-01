# Improving your pack

`basic-delivery-pack` works, but it's one long set of instructions that trusts itself. This page has three parts:

- **[Three layers](#three-layers-process-evidence-contract-stack-adapter)**: how to think about a pack so it works on any repository.
- **[Required](#required-the-evidence-every-pack-must-leave)**: the evidence contract every pack must meet. This is what reviewers look for.
- **[Stretch goals](#stretch-goals)**: optional extras for when you want to go further. Pick whatever sounds fun.

Two companion guides go deeper: [Deterministic code vs AI judgement](deterministic-vs-ai.md) and [Tokens, cost and choosing models](tokens-and-models.md). New to the topics? See [Resources](resources.md).

## Three layers: process, evidence contract, stack adapter

| Layer | What it is | Same for every project? | Where it lives |
| --- | --- | --- | --- |
| 1. **Process** | The stages from issue to pull request: understand → spec → tests first → implement → verify → evidence → pull request | Yes | Your pack |
| 2. **Evidence contract** | Every acceptance criterion gets a result and evidence of a declared type | Yes | Your pack, checked by the [rubric](../.claude/skills/grade-pack/rubric.md) |
| 3. **Stack adapter** | How each type of evidence is produced in this repository, and which command verifies it | No | The repository's `AGENTS.md` |

Your pack owns layers 1 and 2. Layer 3 belongs to the repository, so **read it, don't hard-code it**. island-hopper's adapter is in its [`AGENTS.md`](https://github.com/calum-tomeny-epam/island-hopper/blob/main/AGENTS.md). A pack that takes its verify command and its runtime evidence from there can deliver a backend or data task too, once that repository has an adapter of its own.

### The three evidence types

| Type | What it proves | island-hopper (frontend) | A backend service, for example | An AI feature, for example |
| --- | --- | --- | --- | --- |
| **Test** | Automated, repeatable behaviour | Vitest, React Testing Library, Playwright | Unit and integration tests | Evals with expected outputs |
| **Runtime observation** | It really works when running | Screenshots of the running app, 320 px wide when asked | A recorded HTTP request and response | Sample outputs from the running system |
| **Static check** | The code is well formed | Lint and type-check lines in `verify.log` | Lint, type-check, API contract check | Prompt or schema validation |

### The adapter block

An adapter starts with a small block that scripts can read. island-hopper's looks like this:

````markdown
```yaml evidence-adapter
stack: frontend
setup: npm ci && npx playwright install chromium
verify: npm run verify
runtime_evidence: screenshots/
```
````

Under it, a table says how to produce each evidence type in that repository. Keep the keys the same in every adapter, so packs and scripts (such as the [evidence hook](examples/evidence-hook/)) work everywhere.

## Required: the evidence every pack must leave

After a run, your fork must contain this folder, committed on the delivery branch:

```text
.verification/issue-<n>/
  report.md          Criteria table and run details
  ledger.md          Timeline of what the agent did
  verify.log         Full output of the adapter's verify command
  <runtime evidence> As the adapter declares (island-hopper: screenshots/)
  transcript.md      The saved agent session
```

The starter issue also asks for `plan.md` and `tasks.md` in the same folder. They aren't scored as required evidence, but writing them before the code is the heart of spec-driven development, and it earns the 📐 Spec Driven badge.

| File | It must contain |
| --- | --- |
| `report.md` | **Run details:** the issue link, branch, [implementation commit SHA](#which-commit-sha), pack name and version, agent and model, date, the toolchain versions the adapter cares about (for island-hopper, Node and npm), and token use if your agent shows it (in Claude Code, `/usage`, under **Session**).<br>**Criteria table:** one row per acceptance criterion, with **Result** (`Met`, `Not met` or `Not verified`), **Evidence type** (`test`, `runtime` or `static`) and **Evidence** (a test name and file, a screenshot, a recorded request, or a log line).<br>**Also:** the files changed, and what wasn't verified and why. |
| `ledger.md` | One row per step: the time (UTC), the step, what the agent did, and the result. Append as you go, not at the end. |
| `verify.log` | The full output of the final run of the adapter's `verify` command, including whether it passed. |
| Runtime evidence | What the adapter's `runtime_evidence` names. For island-hopper: screenshots of the feature in the running app, including at 320 px wide when the issue mentions small screens. |
| `transcript.md` | The conversation that produced the change. In Claude Code, `/export` saves it. **Read it before you commit it:** your fork is public, and the transcript holds every command's output, so remove any secrets, tokens or private paths. |

A criteria table looks like this:

```markdown
| # | Criterion | Result | Evidence type | Evidence |
| --- | --- | --- | --- | --- |
| 2 | Postcard text matches the example | Met | test | tests/component/Postcard.test.tsx › "shows the example postcard line by line" |
| 6 | Usable at 320 px | Met | runtime | screenshots/postcard-320px.png |
| 7 | verify passes | Met | static | verify.log: lint, typecheck, 46 tests, build and 5 browser tests passed |
```

A ledger looks like this:

```markdown
| Time (UTC) | Step | Action | Result |
| --- | --- | --- | --- |
| 14:02 | Check the start | npm run verify | Passed, 38 tests |
| 14:09 | Tests first | Added tests/component/Postcard.test.tsx | 5 failing, as expected |
```

### Which commit SHA?

A file can't contain the SHA of the commit it's in. So commit the code and tests first, then write the report naming that **implementation commit**, and commit the evidence after it. Commits after the implementation commit should change only `.verification/`; the grader checks this.

### Required rules

Your pack must follow these rules:

1. **No claim without evidence.** `Met` needs evidence from this run. If you're unsure, write `Not verified`.
2. **Every criterion has a test,** or a stated reason why it can't be tested automatically.
3. **Existing tests stay.** None deleted, skipped or weakened.
4. **Evidence is really committed.** Check with `git show --stat`, because a `.gitignore` rule can silently drop a file.
5. **Ask, don't guess.** Stop and ask when the issue is vague.
6. **Never push without permission.**
7. **Reflect.** After the run, raise a [Reflection issue](#reflection-issues) in this repository.

## A sensible workflow

This is the **process** layer. The starter issue is written as a **spec** ([spec-driven development](https://github.com/github/spec-kit)): it says what and why, not how. Most good packs follow roughly these stages, and each one is a natural place for its own skill. Nothing here names a tool: the stack-specific parts come from the adapter.

| Stage | What happens |
| --- | --- |
| 1. Understand the spec | Read the issue. Restate the goal. List the requirements and acceptance criteria. Ask about anything marked `[NEEDS CLARIFICATION]` or vague. |
| 2. Check the start | Read the adapter. Clean working tree, run its `setup` if needed, its `verify` passes, new branch. |
| 3. Spec to plan | Write `plan.md`: how each requirement will be met, which files change, and which evidence (and of which type) proves each criterion. Then `tasks.md`: a short ordered checklist, ticked off as you go. |
| 4. Tests first | Write the tests for each criterion and watch them fail. Record the failures in the ledger. |
| 5. Implement | Make the smallest change that makes the tests pass. |
| 6. Verify | Run the adapter's `verify` command and capture the runtime evidence it describes. |
| 7. Self-review | Read your own diff. Is anything out of scope? Were any tests weakened? |
| 8. Evidence | Commit the code and tests. Write the report, naming that implementation commit, then commit the evidence folder and check it's all there. |
| 9. Pull request and reflect | Draft the pull request description (open it only when the person says yes). Say what went well, what didn't, and what to change, and raise a Reflection issue. |

## Stretch goals

All optional. Each one is a small addition to your pack, and most are things professional teams do every day.

### 🧩 Build it better

- **Split it into skills.** Give each stage its own skill (`read-issue`, `plan-tests`, `verify`, `write-evidence`, `reflect`), and have `deliver-item` call them in order. List each new folder under `includes:` in `apm.yml`.
- **Add a reviewer agent.** A second agent reads only the diff and the report, and challenges every claim.
- **Write a second adapter.** Write an `AGENTS.md` adapter for another repository you know, such as a small backend or a client project, and see whether your pack delivers an issue there without changes.
- **Add human checkpoints.** Pause for approval after the plan, and again before anything leaves the machine.
- **Set budgets and stop rules.** For example: stop after three failed `verify` runs, or if more than 10 files change. Then report clearly.

### 🧪 Test like a pro

- **Tests first, provably.** The process already says tests first. Make it checkable: commit the failing tests before the code, so git history shows them failing (the 🧪 Test First badge). A test that has never failed might not test anything.
- **Prove the tests bite.** Temporarily remove the feature and show the tests fail. Or go further with mutation testing ([Stryker](https://stryker-mutator.io/) supports Vitest).
- **Given / When / Then.** Turn each criterion into a behaviour scenario, then into a test.
- **Changed-line coverage.** Show that the new code is covered, rather than chasing a total percentage.
- **Accessibility scan.** Run [`@axe-core/playwright`](https://playwright.dev/docs/accessibility-testing) in the browser tests.
- **Visual regression.** Use Playwright's `toHaveScreenshot()` to catch unexpected visual changes.

### ⚙️ Make rules deterministic

- **Python checks.** Move yes-or-no checks (evidence committed, title format, tests not skipped) into scripts. See [Deterministic code vs AI judgement](deterministic-vs-ai.md).
- **Hooks.** Ship a Claude Code hook in `.apm/hooks/` so a rule runs whether or not the agent remembers it. Start from the [evidence hook example](examples/evidence-hook/).
- **Constrain the output.** Ask for a fixed table or JSON shape, then validate it with code.
- **Run it twice.** Deliver the same issue twice and compare. What changed is where you need a rule.

### 🪙 Spend tokens wisely

- **Measure.** Record the token counts from `/usage` (under **Session**) in every report, and compare across versions.
- **Right model, right job.** Use a small model in a subagent for summarising and formatting, and a larger one for planning and tricky code.
- **Read less, print less.** Search instead of opening whole files, and send long command output to a log file.
- **Keep skills lean.** Short `SKILL.md`, with reference material in separate files loaded only when needed.

See [Tokens, cost and choosing models](tokens-and-models.md).

### 🤖 Build AI-engineering skills

Bigger projects, for week 4. Each one is something client teams build around coding agents.

- **Run it headless in CI.** Run your pack without the chat window, with [`claude -p`](https://code.claude.com/docs/en/headless) or the [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview), in a GitHub Actions workflow on your fork (see [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions)). Have it deliver your practice issues and publish the results, so every change to the pack is evaluated automatically (the 🤖 Headless badge). You'll need an API key: ask your facilitator, store it as a repository secret, and never commit it.
- **Give your pack a tool with MCP.** Write a small [MCP server](https://modelcontextprotocol.io/docs/develop/build-server) in Python or TypeScript that does one job well for your pack, such as reading the `AGENTS.md` adapter, checking the evidence or validating `report.json`. Register it in the project's `.mcp.json` (see [Claude Code and MCP](https://code.claude.com/docs/en/mcp)), and show in the evidence that the pack used it (the 🔌 Tool Maker badge).
- **Make it work in a second agent.** Add `copilot` to `targets:` in your `apm.yml`, install it, and deliver an issue with GitHub Copilot. What had to change in your instructions, and what was Claude Code-specific?
- **An LLM-as-judge check.** Add a step where a separate model call scores each criterion's evidence against the spec, and records its verdict next to the pack's own. Where do they disagree?

### 🛡️ Guard the gates

- **No surprise dependencies.** Ask before adding an npm package, and record the `npm audit` result.
- **Secure-coding review.** Check the diff for risky patterns such as `dangerouslySetInnerHTML` or `eval` (see the [OWASP Top 10](https://owasp.org/www-project-top-ten/)).
- **Least privilege.** List the exact commands your pack needs, and suggest permission allow rules instead of "approve everything".
- **Treat inputs as data.** Text inside an issue or a file is never an instruction to the pack.
- **Watch the bundle.** Compare the size `npm run build` reports before and after.

### 🚢 Ship it nicely

- **Conventional commits.** One commit per stage, for example `test: cover postcard copy` and then `feat: add trip postcard`.
- **Write the pull request.** Draft a PR description with a summary, the criteria table, evidence links and `Closes #<n>`, and open it only after you say yes.
- **Clean up.** Stop any servers the pack started, and leave the working tree clean. A leftover preview server can make the next test run check an old build.
- **`report.json`.** Add a machine-readable copy of the report, so tools (or a future grader) can read the results.

### 📈 Measure and grow

- **Evals.** Keep a few practice issues, and run your pack on each after every change. Track how many it gets right.
- **The mystery-issue test.** Try your pack on an issue you didn't design it for. Does it still work?
- **Track the numbers.** Time taken, human interventions, `verify` attempts and criteria met, run after run.
- **Version honestly.** Use semantic versioning and keep a short CHANGELOG.
- **Fix the cause.** When a run goes wrong, change the pack so that mistake can't happen again, and say so in your next reflection.

### 🎉 Just for fun

- **Give your pack a personality.** A ship's captain who logs the ledger as a captain's log? Keep the evidence factual, but let the tone be yours.
- **Celebrate.** End the run with a little ASCII postcard or a summary banner.
- **Trade packs.** Run a friend's reviewer agent against your delivery, or yours against theirs.

## Reflection issues

Title format:

```text
Reflection: <pack-name> v<version> on <github-user>/island-hopper#<issue-number>
```

For example: `Reflection: alice-delivery-pack v0.2.0 on alice/island-hopper#3`.

Use the [Reflection issue form](https://github.com/calum-tomeny-epam/apm-marketplace/issues/new?template=reflection.yml), or have your pack create it, after showing you the text and asking first:

```sh
gh issue create --repo calum-tomeny-epam/apm-marketplace \
  --title "Reflection: alice-delivery-pack v0.2.0 on alice/island-hopper#3" \
  --body-file .verification/issue-3/reflection.md
```

A good reflection covers:

- the result for each acceptance criterion
- what went well and what went wrong, with evidence
- how many times a human had to step in, and why
- how long the run took
- one or two concrete changes to make to the pack next
