# example-delivery-pack

> **Structural guidance only. This is not the answer to the exercise.**
> It shows how a package is packaged, discovered, invoked with an argument,
> and where its report goes. It does not read work items, change code, run
> tests, or verify acceptance criteria. Every run reports `BLOCKED`.

| | |
|---|---|
| Owner | EPAM Cyprus AI Exercise Maintainers (`@calum-tomeny-epam`) |
| Version | see `apm.yml` and [CHANGELOG.md](CHANGELOG.md) |
| Supported harness | Claude Code |
| Skill | `/deliver-item <work-item-id>` |
| Permissions and assumptions | [PERMISSIONS.md](PERMISSIONS.md) |

## What it demonstrates

| Concern | Where |
|---|---|
| APM package metadata | `apm.yml` (`name`, `version`, `author`, `license`, `targets`, `includes`, `x-delivery-pack`) |
| Skill discovery | `.apm/skills/deliver-item/SKILL.md`, folder name equals the skill `name` |
| Argument handling | `$ARGUMENTS` and the validation rules in Step 1 of the skill |
| Installation | `apm install <path-or-marketplace-ref> --target claude` deploys to `.claude/skills/deliver-item/` |
| Minimal report location | `.verification/runs/<work-item-id>/<run-id>/report.md` |

## What it deliberately leaves out

Locating and reading the work item, planning, implementation, testing,
verification, evidence beyond the report, and reflection. Those are the
exercise. Design your own in your package; do not copy this one.

## Installation

```bash
# From island-hopper, with the marketplace cloned next to it
apm install ../apm-marketplace/packages/example-delivery-pack --target claude

# Or through the marketplace
apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace
apm install example-delivery-pack@apm-marketplace --target claude
```

Then, in Claude Code inside island-hopper:

```text
/deliver-item TRIP-001
```

Expected result: one new file,
`.verification/runs/TRIP-001/<run-id>/report.md`, with overall result `BLOCKED`.

## Tests

```bash
make validate-pack PACK=example-delivery-pack
make test-install PACK=example-delivery-pack
bash packages/example-delivery-pack/tests/smoke-install.sh
```

`tests/fixtures/expected-report.md` shows the report shape the skill writes.

## Known limitations

All of the exercise, by design.
