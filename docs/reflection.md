# Package reflection

After each run, your package should look back at how it performed and
propose improvements **to itself**. This is scored (5 points) and, more
usefully, is how the package gets better between runs.

How the package reflects is your design: a section in the skill, a separate
internal skill, a sub-agent, a checklist, a comparison against a fixture. This
page defines only what a useful proposal contains and the safety rules.

## What a useful improvement proposal contains

| Field | Question it answers |
|---|---|
| Struggle | What did the package struggle with? |
| Evidence | Which part of this run shows it (report line, log excerpt, command, file)? |
| Reproduction | How can someone reproduce the limitation (work item, starting commit, steps)? |
| Expected behaviour | What should the improved package do instead? |
| Regression test | What test or fixture would catch a relapse? |

Weak proposal: "Improve testing."

Useful proposal: "The skill marked criterion 2 `PASS` from a unit test that
never renders the empty state (see `commands.log` line 41). Reproduce with
TRIP-001 at commit `abc1234`. Expected: criterion 2 is only `PASS` when a test
or screenshot shows the empty-state text. Regression test: a fixture report
where the only evidence is an unrelated test; the report checker must reject
the `PASS`."

## Where drafts go

Write drafts inside the run directory, for example:

```text
.verification/runs/TRIP-001/<run-id>/improvements/001-empty-state-evidence.md
```

The [package-improvement issue template](../.github/ISSUE_TEMPLATE/package-improvement.yml)
has the same fields, so a human can copy a draft into an issue.

## Safety rules

- A package may **prepare** draft improvement issues about its own package
  directory.
- A package must **not** automatically publish issues, open pull requests,
  push, merge, or edit its own files. Remote issue creation needs explicit
  human approval in the session.
- Proposals are about the package, not about other participants' packages.
