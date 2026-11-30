<!--
Package submissions: fill in every section. Maintainer changes: replace this
template with a short description and delete the package sections.
-->

## Participant and package

- Participant:
- GitHub handle:
- Package name: `packages/<participant>-delivery-pack`
- Package version (from `apm.yml`):

## Approach summary

<!-- How does your /deliver-item work? Agent structure, planning, coding
workflow, verification strategy, evidence, reflection. A few sentences. -->

## Required permissions

<!-- Summarise PERMISSIONS.md: files written, commands run, network access,
any action that needs approval. -->

## Supported agent harness

- Harness and version (for example Claude Code x.y.z):
- Model used for the test run:
- APM version (`apm --version`):

## Assigned work item used for testing

- Work item ID:
- island-hopper starting commit:
- Manual interventions during the run (if any):

## Validation results

<!-- Paste the summary lines. -->

```text
$ make validate-pack PACK=<pack> SUBMISSION=1

$ make marketplace-check

```

## Clean-install result

```text
$ make test-install PACK=<pack>

```

## Evidence sample

<!-- Paste report.md from .verification/runs/<id>/<run-id>/ (or the criteria
table and summary), and list any other evidence files the run produced. Do
not paste secrets or personal data. -->

## Known limitations

<!-- What the package does badly or not at all, and the improvement proposals
it drafted. -->

## Checklist

- [ ] This pull request changes only my package directory, plus the regenerated `apm.yml` entry and `.claude-plugin/marketplace.json` from `make sync`
- [ ] I confirm that no other participant's package, `_template`, `example-delivery-pack` or shared file was changed
- [ ] Every `PASS` in the evidence sample is backed by evidence produced in the run
- [ ] I have worked through [docs/submission-checklist.md](../docs/submission-checklist.md)
