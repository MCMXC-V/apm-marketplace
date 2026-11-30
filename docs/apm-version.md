# APM version and conventions used

| | |
|---|---|
| APM CLI version | **0.36.1** (`apm --version`: "Agent Package Manager (APM) CLI version 0.36.1") |
| Pinned in | `requirements-dev.txt` (`apm-cli==0.36.1`), `.github/workflows/ci.yml` |
| Verified on | 2026-11-30, Windows 11 (Git Bash) and GitHub Actions `ubuntu-latest` |
| Newer releases at the time | 0.39.2 was available; not adopted, to keep participants and CI on the version this repository was verified with |
| Documentation read | <https://microsoft.github.io/apm/> (manifest schema, write primitives, publish to a marketplace, installing from marketplaces, CLI marketplace reference, enterprise security) and <https://github.com/microsoft/apm> |

## Conventions this repository relies on

Each was taken from the documentation and then checked against the installed
CLI.

| Convention | Source / verification |
|---|---|
| A marketplace is an `apm.yml` with a `marketplace:` block (`owner`, `outputs`, `versioning`, `packages`) | `apm marketplace init` scaffold; docs "Publish to a marketplace" |
| In-repository packages use `source: ./packages/<dir>` | `apm marketplace init` scaffold comment; docs monorepo example |
| Entries are managed with `apm marketplace package add|set|remove` | `apm marketplace package --help` |
| `versioning.strategy: per_package` lets each package version independently | docs; `apm pack --check-versions` prints `strategy=per_package` |
| `apm pack` writes `.claude-plugin/marketplace.json`; commit it | `apm pack --help`; observed output |
| `apm pack --check-clean` exits 4 when the committed catalog is stale | `apm pack --help` |
| `apm marketplace check --offline` validates entries; `apm marketplace validate <name>` validates a registered catalog | `apm marketplace check --help`, `validate --help` |
| `apm marketplace add ./apm.yml --name <n> --offline` registers a local catalog | `apm marketplace add --help` examples |
| Skills live at `.apm/skills/<name>/SKILL.md` with `name` and `description` frontmatter; the folder name equals `name` | docs "Write primitives" |
| `includes:` lists published paths | manifest schema |
| `targets:` (plural) selects harnesses; singular `target:` is deprecated | manifest schema; `apm install --help` |
| `x-<name>` top-level keys are vendor extensions | manifest schema; accepted by `apm pack` and `apm install` |
| `apm install <path> --target claude` deploys skills to `.claude/skills/<name>/SKILL.md` | observed in clean consumers |
| `apm install <pkg>@<marketplace>` installs through a registered marketplace | docs; observed |
| `apm audit --ci` checks lockfile consistency, drift and hidden Unicode | `apm audit --help`; observed |
| `apm view --file <path>` reports which package deployed a file | `apm view --help`; observed |
| `APM_HOME` relocates APM's user metadata (registered marketplaces) | `apm install --help`; observed isolation in tests |

## Things APM does not check, so this repository does

`apm pack --dry-run` accepts unknown top-level keys, non-semver versions and
names that do not match the directory. `scripts/validate_pack.py` enforces
those rules. `apm pack --check-clean` compares the catalog with `apm.yml`
entries but not with each package's own version, so
`scripts/validate_marketplace.py` and `scripts/sync_marketplace.py --check`
check that entry versions match package manifests.

## Upgrading APM

1. Read the release notes for every version in between.
2. Update `requirements-dev.txt`, `.github/workflows/ci.yml` and this file.
3. Run `make check` locally and confirm CI is green.
4. Announce the new version to participants.
