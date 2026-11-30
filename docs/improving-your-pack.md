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

## Other things worth thinking about

- **Permissions.** What commands does your pack need? Tell users in your pack's README.
- **Failure.** What should the pack do when tests won't pass? Give up cleanly and report, rather than weakening tests.
- **Scope creep.** Tell the agent to note good ideas for later instead of building them now.
- **Reuse.** Could your pack deliver a different issue, or a different repository, without changes?
