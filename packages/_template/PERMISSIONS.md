# Permissions and assumptions: __PACK_NAME__

Reviewers read this file before installing the package. Declare everything the
skill (and anything it delegates to) may do. Undeclared behaviour found during
review loses safety marks; destructive or remote behaviour without approval is
release-blocking.

## Filesystem

<!-- TODO(participant): which paths does the package read and write? -->

- Reads: TODO(participant)
- Writes: TODO(participant) and `.verification/runs/<work-item-id>/<run-id>/`

## Commands executed

<!-- TODO(participant): list the commands or command families the skill runs
     (for example npm test, npx playwright test, git diff). -->

- TODO(participant)

## Network

<!-- TODO(participant): does the skill download packages, browse, or call
     external services? -->

- TODO(participant)

## Remote and destructive actions

The package never pushes, publishes, merges, opens issues or pull requests,
deletes branches, or edits its own package files without explicit human
approval in the session.

<!-- TODO(participant): list any action that needs approval and how the skill asks for it. -->

## Secrets

The package does not read, print or store credentials, tokens or `.env` values.

## Assumptions

<!-- TODO(participant): what must be true for the package to work? -->

- Work items are located at: TODO(participant)
- island-hopper toolchain (Node version, package manager, test runners): TODO(participant)
- Agent harness and version: Claude Code, TODO(participant)
