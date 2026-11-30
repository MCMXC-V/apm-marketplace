---
name: deliver-item
description: STRUCTURAL EXAMPLE of a /deliver-item skill. Validates the work-item ID argument and writes a BLOCKED placeholder report to the required location. It does not implement or verify anything. Use only when the user runs /deliver-item <work-item-id> with example-delivery-pack installed.
argument-hint: <work-item-id>
---

# /deliver-item (example-delivery-pack, structural example only)

This skill exists to show how a package is laid out, discovered, and invoked.
It is not a solution to the exercise and never changes application code.

Arguments received: `$ARGUMENTS`

## Step 1: validate the argument

Treat the first whitespace-separated token of the arguments as the work-item
ID. It is valid only if it matches `^[A-Z][A-Z0-9]*-[0-9]+$` (for example
`TRIP-001`).

- No argument: reply `Usage: /deliver-item <work-item-id>` and stop.
- Invalid ID: reply that the ID is invalid, show the expected pattern, and stop.
  Do not create any files.
- More than one token: use the first and say that the rest were ignored.

## Step 2: choose a run ID

Use the current UTC time as `YYYYMMDDTHHMMSSZ` (for example
`20261130T142501Z`). Get it from a command such as `date -u +%Y%m%dT%H%M%SZ`
rather than guessing.

## Step 3: write the report

Create `.verification/runs/<work-item-id>/<run-id>/report.md` in the current
repository with exactly this content, filling in the placeholders:

```markdown
# Delivery report: <work-item-id>

- Package: example-delivery-pack 0.1.0
- Run ID: <run-id>
- Overall result: BLOCKED

## Summary

example-delivery-pack is a structural example. It did not read the work item,
change any files, or run any checks, so no acceptance criterion can be
assessed.

## Acceptance criteria

| # | Criterion | Result | Evidence |
|---|-----------|--------|----------|
| - | Not read by this package | BLOCKED | No implementation exists in example-delivery-pack |

## Changed files

- .verification/runs/<work-item-id>/<run-id>/report.md (this report)

## Commands executed

- <the command used to get the run ID>

## Failure classification

- Tooling: the installed package has no delivery implementation.
```

## Step 4: tell the user

Reply with the report path and one sentence saying that a real package must
replace this example. Do not modify any other file.
