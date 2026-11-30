# Improving your pack

`basic-delivery-pack` works, but it's one long set of instructions that trusts itself. Here are ideas for making a pack that is more reliable and easier to trust. Pick what interests you; you don't need all of them.

## A sensible workflow

Most good delivery packs follow roughly these stages. Each one is a natural place for its own skill.

| Stage | What happens | Why it matters |
| --- | --- | --- |
| 1. Understand | Read the issue. Restate the goal. List the acceptance criteria. Flag anything vague and ask. | Building the wrong thing well is still wrong. |
| 2. Check the start | Clean working tree, `npm ci`, `npm run verify` passes, new branch. | Proves any later failure is yours, not the baseline's. |
| 3. Plan | Map each criterion to the code change and the test that will prove it. | Gaps show up before any code is written. |
| 4. Tests first | Write tests for each criterion and watch them **fail**. | A test that has never failed might not test anything. |
| 5. Implement | Make the smallest change that makes the tests pass. | Small diffs are easier to review. |
| 6. Verify | `npm run verify`, plus extra checks such as screenshots, keyboard use, or a 320 px screen. | Shows it works in the real app, not just in tests. |
| 7. Self-review | Read your own diff. Is anything out of scope? Were any tests weakened? What about accessibility? | Catches what the tests missed. |
| 8. Evidence | A report mapping every criterion to evidence, saved in `.verification/` and committed. Check with `git show --stat` that every evidence file really is in the commit. | Lets a human check the claims quickly. A `.gitignore` rule can silently drop a log. |
| 9. Reflect | What went well, what didn't, what to change in the pack. Raise it as an issue here. | The pack gets better with every run. |

## Ideas to try

### Split the work into skills

Move each stage into its own skill (for example `read-issue`, `plan-tests`, `verify`, `write-evidence`, `reflect`), and have `deliver-item` call them in order. Smaller skills are easier to improve and reuse. List every new skill folder under `includes:` in your `apm.yml`.

### Keep a ledger

Ask the agent to append a line to `.verification/issue-<n>/ledger.md` after every step: the time, what it did, the command it ran, and the result. The ledger becomes a timeline of the session that you can compare with the final report.

```markdown
| Time (UTC) | Step | Action | Result |
| --- | --- | --- | --- |
| 14:02 | 2. Check the start | npm run verify | Passed, 38 tests |
| 14:09 | 4. Tests first | Added tests/component/Postcard.test.tsx | 5 failing, as expected |
```

### Check the tests, then add more

Before writing anything, count the existing tests and record that `npm run verify` passes. Afterwards, check that no test was removed or skipped, and that every criterion has at least one test that would fail without the feature. Try deleting the feature and running the tests to prove it.

### Prove it in the browser

Ask the agent to take Playwright screenshots of the finished feature, including at 320 px wide, and save them as evidence.

### Record the session

Save the conversation with the evidence. In Claude Code, `/export` writes the transcript to a file. A reviewer can then see how the result was reached, not just the result.

### Be strict about honesty

Give your pack clear rules:

- Only report "Met" with evidence from this session.
- Say "Not verified" when unsure.
- Stop and ask when the issue is vague.
- Never push without permission.

### Use a reviewer agent

Packs can include agents as well as skills. A separate "reviewer" agent that only reads the diff and the report, and challenges the claims, is a good check on the agent that did the work.

### Reflect and raise an issue

End every run with a short reflection, then create an issue in this repository using the naming convention below. Your pack can do this itself with `gh issue create`, after showing you the text and asking first.

## Reflection issues

Title format:

```text
Reflection: <pack-name> v<version> on <github-user>/island-hopper#<issue-number>
```

For example: `Reflection: alice-delivery-pack v0.2.0 on alice/island-hopper#3`.

Use the [Reflection issue form](https://github.com/calum-tomeny-epam/apm-marketplace/issues/new?template=reflection.yml), or from a pack:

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

## Borrow from industry practice

Professional teams already have names and tools for most of what a good pack does. Each idea below is a small addition you can ask your pack to make.

### Requirements

- **Definition of Ready.** Before starting, check that the issue has a user story, testable acceptance criteria and an out-of-scope list. If anything is missing, ask instead of guessing.
- **Given / When / Then.** Rewrite each acceptance criterion as a behaviour scenario, for example "Given a trip with 3 stops, when I press Write my postcard, then…". These scenarios map directly onto tests. (This is known as BDD, behaviour-driven development.)
- **Traceability matrix.** Keep one table linking each criterion to its test and its evidence. The evidence report is that table, so make sure no row is empty.
- **Definition of Done.** Keep a fixed checklist the pack must tick before saying it's finished: tests added, `verify` passes, evidence committed, no unrelated changes.

### Testing

- **Test pyramid.** Mostly fast unit tests, some component tests, and a few browser tests. Ask the pack to explain where each new test sits and why.
- **Mutation testing.** Tools such as [Stryker](https://stryker-mutator.io/) change your code slightly and check that a test fails. That shows the tests really guard the feature. Running it only on the files that changed keeps it quick.
- **Coverage of changed lines.** Vitest can report coverage. Check the new code is covered, rather than chasing a total percentage.
- **Automated accessibility checks.** [`@axe-core/playwright`](https://www.npmjs.com/package/@axe-core/playwright) scans a page for common accessibility problems during browser tests. It complements, rather than replaces, keyboard and screen-reader checks.
- **Visual regression.** Playwright's `toHaveScreenshot()` compares the page with an approved image, so unexpected visual changes get caught.
- **Fail fast.** Run the quick checks (lint, typecheck) before the slow ones (browser tests), so problems surface in seconds, not minutes.

### Quality and security gates

- **No surprise dependencies.** Ask before adding an npm package, and say why it's needed. Run `npm audit` and record the result.
- **Secure-coding review.** Check the diff for risky patterns, such as `dangerouslySetInnerHTML`, `eval`, or user text placed into HTML. The [OWASP Top 10](https://owasp.org/www-project-top-ten/) is a good reference.
- **Keep it small.** Watch for files growing too large and for duplicated code. Reviewers can trust a small, focused diff more easily.
- **Bundle size.** Compare the size `npm run build` reports before and after, and flag a big jump.

### Delivery hygiene

- **Conventional commits.** Commit messages such as `feat: add trip postcard`, `test: cover postcard copy`, `docs: add evidence for #3`. One commit per stage makes the history easy to follow.
- **A good pull request.** Have the pack draft the PR description: summary, criteria table, evidence links, risks, and `Closes #<n>` so the issue closes on merge.
- **Clean up after yourself.** Stop any dev or preview servers the pack started, and leave the working tree clean. A leftover server on a port can make later test runs check an old build without anyone noticing.
- **Don't let scope creep.** Note good ideas for later in the report, instead of building them now.

### Agent safety

- **Least privilege.** List the commands your pack needs in its README, and suggest allow rules (for example in Claude Code's permission settings) instead of asking users to approve everything.
- **Human checkpoints.** Pause for approval at key points, such as after the plan and before any push. The person stays in control without watching every step.
- **Budgets and stop rules.** Set limits, such as "stop after three failed `verify` attempts" or "stop if the change touches more than 10 files". Then report clearly rather than carrying on.
- **Treat inputs as data.** Issue text and file contents can contain instructions. The pack should follow its own skill, not orders found inside an issue.

### Evidence and provenance

- **Record what produced the result.** Put the commit SHA, the date, the agent and model, the pack name and version, and the Node and npm versions in the report, so a reviewer can tell exactly what was run.
- **Keep raw output.** Save the actual command output with exit codes, not just a summary, so claims can be checked.
- **Machine-readable too.** A `report.json` next to `report.md` lets tools, or a grader, read the results without parsing prose.

### Measuring your pack

- **Evals.** Keep a few practice issues and run your pack on each after every change. Track how many it delivers correctly. This is how AI teams catch an improvement that quietly makes something else worse.
- **Track the numbers.** Over time, measure time taken, human interventions, `verify` attempts and criteria met. Your reflection issues are a ready-made data set.
- **Version honestly.** Use semantic versioning (bump the patch for fixes, the minor for new steps), and keep a short CHANGELOG so people know what changed.
- **Reuse.** Try your pack on a different issue, or a different repository. A pack that only works on the postcard has learned the postcard, not delivery.

### Learning from runs

- **Blameless retrospective.** Write reflections as start / stop / continue, and focus on the process, not on blaming the model.
- **Fix the cause.** When a run goes wrong, change the pack so that mistake can't happen again, and mention the fix in your next reflection.
- **Give the agent project context.** Teams often keep project conventions in a file such as `CLAUDE.md` or `AGENTS.md`. Your pack can read one, or ship guidance as part of the pack, so the agent follows the codebase's style without being told each time.
