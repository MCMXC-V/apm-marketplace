# __PACK_NAME__

> TODO(participant): replace this paragraph with a short summary of your
> approach to `/deliver-item`.

| | |
|---|---|
| Owner | __PARTICIPANT__ (`@__OWNER_GITHUB__`) |
| Version | see `apm.yml` and [CHANGELOG.md](CHANGELOG.md) |
| Supported harness | Claude Code (`targets: [claude]` in `apm.yml`) |
| Skill | `/deliver-item <work-item-id>` |
| Permissions and assumptions | [PERMISSIONS.md](PERMISSIONS.md) |

## Approach

<!-- TODO(participant): describe your design. Suggested headings:
     planning, implementation workflow, verification strategy, evidence
     produced, reflection mechanism, internal skills or agents. -->

## Installation

From a clean checkout of `island-hopper` (Claude Code target):

```bash
# From a local clone of the marketplace
apm install ../apm-marketplace/packages/__PACK_NAME__ --target claude

# Or, once merged, through the marketplace
apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace
apm install __PACK_NAME__@apm-marketplace --target claude
```

The skill is deployed to `.claude/skills/deliver-item/SKILL.md`. Start Claude
Code in `island-hopper` and run:

```text
/deliver-item TRIP-001
```

Uninstall before trying a different package:

```bash
apm uninstall <the dependency entry shown in island-hopper/apm.yml>
```

## Evidence

Every run writes at least `.verification/runs/<work-item-id>/<run-id>/report.md`
inside `island-hopper`.

<!-- TODO(participant): list any additional evidence your package produces
     (command logs, test output, criteria mapping, screenshots, run manifest). -->

## Tests

```bash
# Package checks and clean-consumer install, from the marketplace root
make validate-pack PACK=__PACK_NAME__
make test-install PACK=__PACK_NAME__

# Or run this package's own smoke test directly
bash packages/__PACK_NAME__/tests/smoke-install.sh
```

<!-- TODO(participant): describe any further tests or fixtures you add under tests/. -->

## Known limitations

<!-- TODO(participant): be honest. Reviewers score reflection, not perfection. -->
