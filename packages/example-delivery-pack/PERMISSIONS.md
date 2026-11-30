# Permissions and assumptions: example-delivery-pack

## Filesystem

- Reads: nothing.
- Writes: `.verification/runs/<work-item-id>/<run-id>/report.md` only.

## Commands executed

- `date -u +%Y%m%dT%H%M%SZ` (or an equivalent) to choose the run ID.

## Network

- None.

## Remote and destructive actions

- None. The skill never pushes, publishes, merges, opens issues, deletes files,
  or edits its own package.

## Secrets

- The skill does not read, print or store credentials, tokens or `.env` values.

## Assumptions

- Work items are not read, so no location is assumed.
- Harness: Claude Code with skill support (`$ARGUMENTS` substitution).
- The current working directory is the root of the target repository.
