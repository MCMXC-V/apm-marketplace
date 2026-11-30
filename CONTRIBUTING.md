# Contributing

There are two kinds of contribution, with different rules.

## Participant package contributions

You own `packages/<you>-delivery-pack/` and nothing else.

1. Scaffold with `./scripts/create-pack.sh <you> --github <handle>`; do not
   copy another participant's package.
2. Run `make sync` after creating the package and after every version bump.
3. Keep the pull request to your package directory plus the regenerated
   `apm.yml` entry and `.claude-plugin/marketplace.json`.
4. Do not modify another participant's package, `_template`,
   `example-delivery-pack`, scripts, docs, CI or other shared files. Propose
   shared changes in a separate pull request or an issue.
5. Bump `version` in `apm.yml` and add a `CHANGELOG.md` entry for every change
   after your first merge.
6. Fill in the pull-request template and the
   [submission checklist](docs/submission-checklist.md).

Branch naming suggestion: `<you>/delivery-pack`.

### Required checks

CI runs on every pull request. Locally:

```bash
make validate-pack PACK=<you>-delivery-pack SUBMISSION=1
make test-install PACK=<you>-delivery-pack
make marketplace-check
make boundaries BASE=origin/main
```

### Improving your package after review

Use the "Package improvement" issue template for proposals about your own
package. Your package may draft these, but a human files them.

## Maintainer contributions

Maintainers own `apm.yml` (outside generated entries), `scripts/`, `tests/`,
`docs/`, `.github/`, `_template`, `example-delivery-pack` and root files.

- Run `make check` before opening a pull request.
- Do not mix maintainer changes with a participant's package changes.
- Keep `example-delivery-pack` structural. It must never become a working
  solution participants can copy.
- Template changes do not propagate to existing packages; tell participants
  what changed.
- Record significant decisions as ADRs in `docs/adr/`.

## Style

- Shell scripts: Bash with `set -euo pipefail`, LF line endings, run from any
  working directory.
- Python: standard library plus PyYAML, compatible with Python 3.8.
- Documentation: plain English, short sentences, commands that have actually
  been run.

## Conduct and security

Follow the [code of conduct](CODE_OF_CONDUCT.md). Report security problems as
described in [SECURITY.md](SECURITY.md), not in public issues.
