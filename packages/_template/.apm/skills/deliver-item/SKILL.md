---
name: deliver-item
description: Deliver a software work item end to end (read it, implement it, verify every acceptance criterion, write an evidence report). Use when the user runs /deliver-item <work-item-id>, for example /deliver-item TRIP-001.
argument-hint: <work-item-id>
---

# /deliver-item (placeholder from __PACK_NAME__)

> TODO(participant): this file is a placeholder. Replace everything below the
> "Contract" section with your own design. Nothing here is the answer; it only
> restates what every package must do.

Work item requested: `$ARGUMENTS`

## Until this skill is implemented

If you are an agent reading this and the TODO markers above are still present,
do not modify the repository. Tell the user that `__PACK_NAME__` is an
unimplemented template and stop.

## Contract (keep, and make your design satisfy it)

Every `/deliver-item` implementation must:

1. Read the referenced work item.
2. Identify its acceptance criteria.
3. Inspect the target repository.
4. Plan and implement the requested change.
5. Run appropriate tests and checks.
6. Report the result of each acceptance criterion using exactly one of:
   `PASS`, `FAIL`, `PARTIAL`, `BLOCKED`, `ERROR`, `HUMAN_REVIEW_REQUIRED`.
7. Never claim a pass without actual evidence.
8. Distinguish application failure, ambiguous requirements, and tooling failure.
9. List changed files and commands executed.
10. Write a report to `.verification/runs/<work-item-id>/<run-id>/report.md`.

After the run, assess the package's own performance and draft improvement
proposals in the run directory. Never publish issues, push, merge, or edit the
package itself without explicit human approval.

## Your design

<!-- TODO(participant): argument handling. What is a valid work-item ID? What happens with none, or several? -->

<!-- TODO(participant): where does island-hopper keep work items, and how will you find and read one? Record this assumption in PERMISSIONS.md. -->

<!-- TODO(participant): how will you extract acceptance criteria, and what do you do when one is ambiguous? -->

<!-- TODO(participant): planning method, coding workflow, and any internal skills or agents you delegate to. -->

<!-- TODO(participant): verification strategy. Which tests, checks, browsers or screenshots prove each criterion? -->

<!-- TODO(participant): how is the run ID chosen, and what goes in the report directory beyond report.md? -->

<!-- TODO(participant): reflection. How does the package judge its own run and draft improvements? -->
