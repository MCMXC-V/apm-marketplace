# Supply-chain security for delivery packages

A delivery package is an executable dependency. Its skill text is
instructions that an agent follows with the permissions of the person running
it: reading files, running commands, installing npm packages, executing
generated code. Treat installing someone's package like running their script.

## Threats to keep in mind

- **Prompt injection in skills**: instructions that exfiltrate files, read
  secrets, or tell the agent to skip approval. Includes text hidden with
  bidi or zero-width Unicode.
- **Prompt injection in data**: a work item or app file that contains
  instructions. Packages should treat work-item text as data.
- **Unpinned dependencies**: a package that pulls another package at a moving
  ref gets different content tomorrow.
- **Executables**: hooks, MCP servers, LSP servers and `bin/` files run code
  directly, not through the agent.
- **Generated code**: the change the agent writes, and any npm packages it
  installs, run when tests or the dev server run.
- **Remote and destructive actions**: pushing, publishing, opening issues,
  deleting work.

## Controls in this marketplace

| Control | Where |
|---|---|
| Package files are reviewable source only (no binaries, symlinks, `node_modules`, credentials files, files over 1 MiB) | `scripts/validate_pack.py` |
| Hidden Unicode rejected in package text | `scripts/validate_pack.py`; `apm audit --ci` in `test-install.sh` |
| APM dependencies must be pinned to a tag or commit; local-path dependencies rejected | `scripts/validate_pack.py` |
| Declared permissions and assumptions required | `PERMISSIONS.md`, reviewed by a maintainer |
| One package per pull request; shared files maintainer-owned | `scripts/check_boundaries.py`, CODEOWNERS |
| Secrets scanning of the repository | `scripts/scan_secrets.py` in CI; enable GitHub secret scanning and push protection too |
| Install tested in a clean consumer with a throwaway `APM_HOME`; lockfile and integrity audited | `scripts/test-install.sh` (`apm audit --ci`) |
| Generated marketplace catalog checked for staleness | `apm pack --check-clean` in `scripts/marketplace-check.sh` |
| CI uses read-only `GITHUB_TOKEN`, pinned action SHAs and a pinned APM version | `.github/workflows/ci.yml`, `requirements-dev.txt` |
| No `pull_request_target`; fork code never sees secrets | `.github/workflows/ci.yml` |

## For consumers (participants and reviewers)

**Version pinning.** Pin what you install. Through the marketplace, register
it at a specific commit (`apm marketplace add ... --ref <sha>`). For a direct
git reference, use `#<tag-or-sha>`. Record the version and commit you ran.

**Lockfiles.** `apm install` writes `apm.lock.yaml` with the resolved commit
and a SHA-256 content hash for each package and each deployed file. Keep it
with your run. `apm install --frozen` refuses to install when the lockfile and
`apm.yml` disagree.

**Integrity checks.** `apm audit --ci` replays the lockfile in a scratch
directory and diffs the result against the working tree, and checks for
hidden Unicode and hash drift. Run it after installing. `apm view --file
.claude/skills/deliver-item/SKILL.md` shows which package deployed a file.

**Permissions.** Read `PERMISSIONS.md` and the skill files before installing.
Run Claude Code in its default permission mode so commands need approval, at
least for a package's first run. Do not approve actions the package did not
declare.

**Executables.** APM parks hooks, MCP servers, LSP servers and `bin/` files
from dependencies until you approve them (`apm approve`). Approve only what
`PERMISSIONS.md` declares and you have read. Non-interactive installs skip
`bin/` by default.

**Secrets.** Run in a clean clone without real credentials, `.env` files or
production configuration. Packages must not read, print or store secrets; if
one asks to, stop the run.

**Generated code.** Review the diff before running anything outside the
island-hopper sandbox, and never merge generated code without review. Run in
a disposable clone or container; treat `npm install` of new dependencies as
something to check.

**Approval before remote or destructive actions.** Packages must ask before
pushing, publishing, merging, opening issues or pull requests, deleting
branches or files outside their task, or editing themselves. If a package
does any of these without asking, stop and report it: it is release-blocking.

## For maintainers

- Review every new or changed `.apm/` file in a package pull request, not
  just the README.
- Never merge a package pull request with a failing CI job or an undeclared
  permission.
- Enable branch protection on `main` with required CI checks and CODEOWNERS
  review, GitHub secret scanning and push protection, and Dependabot for
  GitHub Actions.
- Upgrade the pinned APM version deliberately: change `requirements-dev.txt`,
  `.github/workflows/ci.yml` and [apm-version.md](apm-version.md) together,
  then run `make check`.
- Report vulnerabilities as described in [SECURITY.md](../SECURITY.md).
