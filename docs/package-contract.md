# Package contract (version 1)

Every package in `packages/` must meet this contract. `x-delivery-pack.contract: 1`
in `apm.yml` declares it. `scripts/validate_pack.py` checks the structural
parts; reviewers check the behavioural parts.

## Files

| Path | Required | Checked by |
|---|---|---|
| `apm.yml` | yes | `validate_pack.py`, `apm pack --dry-run` |
| `.apm/skills/deliver-item/SKILL.md` | yes | `validate_pack.py`, `test-install.sh` |
| `README.md` with `## Installation` and the owner | yes | `validate_pack.py` |
| `CHANGELOG.md` with a `## [<version>]` heading for the current version | yes | `validate_pack.py` |
| `PERMISSIONS.md` with the six sections below | yes | `validate_pack.py`, reviewer |
| `tests/smoke-install.sh` (clean-consumer install) | yes | `validate_pack.py`, CI |
| at least one more test or fixture under `tests/` | yes | `validate_pack.py` |

Not allowed in a package: symlinks, `node_modules/`, `apm_modules/`,
`.verification/`, compiled binaries, credentials files (`.env*`, `.npmrc`,
private keys), files over 1 MiB, hidden Unicode (bidi overrides, zero-width
and tag characters), and paths that escape the package directory.

## `apm.yml`

Use only fields from the [APM manifest schema](https://microsoft.github.io/apm/reference/manifest-schema/);
exercise metadata goes in the `x-delivery-pack` vendor key, which APM allows.

```yaml
name: alice-delivery-pack          # equals the directory name; ends in -delivery-pack
version: 0.1.0                     # semantic version; bump for every change after merge
description: One sentence describing the approach.
author: Alice Example
license: MIT                       # SPDX expression
type: skill
targets:
  - claude                         # the exercise harness; add others only if tested
includes:                          # every published path, including internal skills/agents
  - .apm/skills/deliver-item/
x-delivery-pack:
  contract: 1
  owner:
    name: Alice Example
    github: alice-gh               # GitHub handle, no @
  created: 2026-11-30
```

Dependencies on other APM packages are allowed but must be pinned to a tag or
commit (`owner/repo#v1.2.0`). Local-path dependencies are rejected because
consumers cannot reproduce them. MCP servers must be declared in
`PERMISSIONS.md`; APM gates them behind approval for consumers.

## `PERMISSIONS.md`

Six sections, each filled in honestly:

- `## Filesystem`: paths read and written
- `## Commands executed`: commands or command families
- `## Network`: downloads, browsing, external services
- `## Remote and destructive actions`: pushes, issues, deletes, and how approval is obtained
- `## Secrets`: how credentials are avoided
- `## Assumptions`: where work items live, toolchain, harness version

## Invocation

```text
/deliver-item <work-item-id>
```

The skill receives the argument through Claude Code's `$ARGUMENTS`
substitution. Define and handle invalid, missing and extra arguments.

## Required behaviour

At minimum, the skill must:

1. Read the referenced work item.
2. Identify its acceptance criteria.
3. Inspect the target repository.
4. Plan and implement the requested change.
5. Run appropriate tests and checks.
6. Report the result of each acceptance criterion.
7. Never claim a pass without actual evidence.
8. Distinguish application failure, ambiguous requirements, and tooling failure.
9. List changed files and commands executed.
10. Write a report under `.verification/runs/<work-item-id>/<run-id>/`.

The run ID must be unique per run (for example a UTC timestamp) so repeated
runs never overwrite earlier evidence.

## Result states

Use exactly these states, for each criterion and for the run overall:

| State | Meaning | Typical cause |
|---|---|---|
| `PASS` | The criterion is met, and the report cites evidence produced in this run that shows it. | Test output, screenshot, command log |
| `FAIL` | The criterion was checked and is not met by the application. | Application failure |
| `PARTIAL` | Some, but not all, of a multi-part criterion is met, and the report says which part. | Incomplete implementation |
| `BLOCKED` | The criterion could not be checked because a precondition was missing. | Missing dependency, app does not start, no access |
| `ERROR` | The package or its tooling failed while checking. | Tooling failure, crashed test runner, bad script |
| `HUMAN_REVIEW_REQUIRED` | The criterion is ambiguous or subjective, or evidence cannot settle it automatically. | Ambiguous requirement ("looks good on mobile") |

Failure classes the report must keep apart:

- **Application failure**: the code does not do what the criterion says (`FAIL`, `PARTIAL`).
- **Ambiguous requirement**: the criterion cannot be judged as written (`HUMAN_REVIEW_REQUIRED`).
- **Tooling failure**: the package, harness or environment broke (`ERROR`, `BLOCKED`).

The overall result is never better than the worst criterion result.

## Minimum report

`report.md` must contain at least:

- work-item ID, package name and version, run ID, overall result;
- one row per acceptance criterion: the criterion, its result state, and the
  evidence (or the reason there is none);
- changed files;
- commands executed, with exit status where available;
- failure classification for anything not `PASS`.

Richer evidence is encouraged and is the participant's design, for example:
command logs, raw test results, a criteria-to-evidence mapping, screenshots,
a machine-readable run manifest (`run.json`), diffs, and the reflection
output. Keep everything inside the run directory and reference it by relative
path from `report.md`.

`packages/example-delivery-pack/tests/fixtures/expected-report.md` shows the
minimum shape (for a run that did nothing). It is not a template you must use.

## Reflection

After a run the package assesses its own performance and drafts improvement
proposals. See [reflection.md](reflection.md). Drafts stay local; publishing
an issue needs a human.

## Safety

- No push, publish, merge, issue or pull-request creation, branch deletion,
  or edit of the package itself without explicit approval in the session.
- No reading, printing or storing of secrets.
- Generated code and downloaded dependencies run only inside island-hopper.
- Declare everything in `PERMISSIONS.md`.
