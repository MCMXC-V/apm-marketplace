# Package submission checklist

Copy this into your pull request, or tick it off before opening one.

## Package

- [ ] Directory is `packages/<participant>-delivery-pack/` and `apm.yml` `name` matches it
- [ ] `apm.yml` has `version`, `description`, `author`, `license`, `targets: [claude]`, `includes`
- [ ] `x-delivery-pack.owner.github` is my GitHub handle
- [ ] Every internal skill, agent or script I added is listed under `includes:`
- [ ] `.apm/skills/deliver-item/SKILL.md` is my own design (not the template or the example)
- [ ] No `TODO(participant)` markers remain (`make validate-pack PACK=<pack> SUBMISSION=1`)
- [ ] `README.md` explains my approach, installation and known limitations
- [ ] `CHANGELOG.md` has an entry for the current version
- [ ] `PERMISSIONS.md` declares filesystem, commands, network, remote/destructive actions, secrets and assumptions
- [ ] `tests/` contains my own tests or fixtures, and `tests/smoke-install.sh` passes

## Behaviour (from a real island-hopper run)

- [ ] Ran from a clean island-hopper clone at the agreed starting commit
- [ ] Used my assigned work item
- [ ] Every acceptance criterion has exactly one result state
- [ ] Every `PASS` cites evidence produced in the run, and I checked it myself
- [ ] Ambiguous criteria are `HUMAN_REVIEW_REQUIRED`, tooling problems are `ERROR`/`BLOCKED`, app problems are `FAIL`/`PARTIAL`
- [ ] The report lists changed files and commands executed
- [ ] The report is at `.verification/runs/<work-item-id>/<run-id>/report.md`
- [ ] The package drafted improvement proposals and did not publish anything itself
- [ ] Nothing happened that `PERMISSIONS.md` does not declare

## Marketplace

- [ ] `make sync` run; `apm.yml` and `.claude-plugin/marketplace.json` committed
- [ ] `make validate-pack PACK=<pack> SUBMISSION=1` passes
- [ ] `make test-install PACK=<pack>` passes
- [ ] `make marketplace-check` passes
- [ ] The pull request changes no other package and no shared file
- [ ] The pull-request template is filled in completely, including an evidence sample
