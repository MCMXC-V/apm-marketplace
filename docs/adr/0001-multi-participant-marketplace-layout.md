# ADR 0001: Multi-participant marketplace layout

- Status: accepted
- Date: 2026-11-30
- Deciders: marketplace maintainers

## Context

Many participants each build an independent APM package that provides the
same skill name, `/deliver-item`, and contribute it to one marketplace.
Reviewers must install packages one at a time into clean copies of
island-hopper and compare them. We need:

- isolation, so one participant cannot break or edit another's package;
- independent versioning and release;
- a single catalog consumers can register with `apm marketplace add`;
- CI that validates only what changed and prevents stale generated files;
- no invented formats: only what APM 0.36.1 supports.

## Decision

1. **One repository, one directory per package.** Packages live at
   `packages/<participant>-delivery-pack/`. This is APM's documented
   monorepo marketplace pattern: entries use local sources
   (`source: ./packages/<dir>`). One repository keeps CI, templates and
   review in one place, and lets consumers install by path or through the
   marketplace.
2. **Root `apm.yml` is the marketplace manifest.** Its `marketplace:` block is
   the authoring source; `apm pack` generates
   `.claude-plugin/marketplace.json`, which is committed so `apm marketplace
   add calum-tomeny-epam/apm-marketplace` can discover it.
3. **Entries are generated, not hand-written.** `scripts/sync_marketplace.py`
   (`make sync`) derives one entry per package directory and applies it with
   `apm marketplace package add|set|remove`, then runs `apm pack`. CI checks
   that entries match `packages/` and that `marketplace.json` is not stale
   (`apm pack --check-clean`). Merge conflicts in these files are resolved by
   re-running `make sync`.
4. **`versioning.strategy: per_package`.** Each participant releases on their
   own schedule; `apm pack --check-versions` enforces the strategy, and our
   validator enforces that entry versions equal package versions.
5. **`_template` is not a package.** It holds placeholders, is never listed,
   and is tested by scaffolding a throwaway package from it
   (`make scaffold-smoke`). `example-delivery-pack` is listed so the
   marketplace path can be tested end to end, and is labelled as structural
   guidance only.
6. **Ownership boundaries.** Maintainers own every shared file (CODEOWNERS).
   A pull request that touches a participant package may change only that
   package plus that package's generated entries in `apm.yml` and
   `marketplace.json`. `scripts/check_boundaries.py` enforces this in CI by
   comparing parsed YAML and JSON, not just file names.
7. **Exercise metadata in an `x-` vendor key.** Owner and contract version go
   in `x-delivery-pack`, which the APM manifest schema allows, instead of new
   top-level fields.
8. **Claude Code target.** Packages declare `targets: [claude]`; the skill
   deploys to `.claude/skills/deliver-item/SKILL.md` in the consumer.

## Alternatives considered

- **One repository per participant, catalog-only marketplace.** Stronger
  isolation, but every participant needs tags, CI and repository settings;
  reviewers juggle many repositories; template changes do not propagate.
  Rejected for an exercise, still possible later because entries can point
  at external sources.
- **Hand-edited marketplace entries.** Simple, but every participant pull
  request edits the same YAML lines, causing conflicts and drift. Rejected in
  favour of generation plus drift checks.
- **Lockstep versioning.** APM's default; would force every package to share
  the marketplace version. Rejected.
- **Unique skill names per package** (for example `/alice-deliver-item`).
  Would allow installing several packages together, but the exercise
  requires the same invocation for every package. Rejected; reviewers install
  one package per clean copy instead.

## Consequences

- Participant pull requests are small and reviewable, and CI validates each
  changed package independently.
- Two packages cannot be installed into one consumer at the same time; the
  reviewer guide requires one package per clean copy.
- Maintainers must review skill content and `PERMISSIONS.md`, because a
  package is executable instructions.
- Upgrading APM is a deliberate, repository-wide change.
