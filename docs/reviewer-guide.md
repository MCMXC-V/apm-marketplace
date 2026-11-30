# Reviewer guide

How to install two or more packages and compare them fairly.

## Principles

- **Same starting point**: every package runs against the same island-hopper
  commit.
- **Same work item**: every package gets the same assigned work item.
- **Fresh environment**: each package gets its own clean copy of
  island-hopper, with no files left from another package's run.
- **One package at a time**: all packages provide a skill named
  `deliver-item`, so two installed together would collide in
  `.claude/skills/deliver-item/`. Never install more than one per copy.
- **Pinned versions**: record the marketplace commit and package version you
  reviewed.

## 1. Prepare

```bash
apm --version                      # 0.36.1, matching CI
mkdir review && cd review
START=<agreed island-hopper commit>
ITEM=TRIP-001                      # the assigned work item
```

Before installing, read each package's `PERMISSIONS.md` and its
`.apm/skills/` content on GitHub. Packages are executable instructions; see
[supply-chain-security.md](supply-chain-security.md).

## 2. Register the marketplace, pinned to a commit

```bash
MKT_SHA=<marketplace commit on main being reviewed>
apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace --ref "$MKT_SHA"
apm marketplace browse apm-marketplace
```

## 3. For each package, in its own clean copy

```bash
PACK=alice-delivery-pack
git clone <island-hopper-url> "$PACK" && cd "$PACK"
git checkout --detach "$START"
git status --short                 # must print nothing

apm install "$PACK@apm-marketplace" --target claude
apm view --file .claude/skills/deliver-item/SKILL.md    # confirms which package deployed the skill
grep -A3 "$PACK" apm.lock.yaml                          # resolved commit and content hash

claude
# > /deliver-item TRIP-001
```

Either form records the dependency pinned to the commit in `apm.yml`
(`calum-tomeny-epam/apm-marketplace/packages/<pack>#<sha>`). If the
marketplace was registered without `--ref`, pin per install instead:

```bash
apm install "$PACK@apm-marketplace#$MKT_SHA" --target claude
```

Without either, APM warns that the dependency is unpinned (the lockfile still
records the resolved commit).

Alternative without the marketplace registration, from a local clone of this
repository checked out at `$MKT_SHA`:

```bash
apm install ../apm-marketplace/packages/$PACK --target claude
```

Repeat for the next package in a new directory. To reuse a directory instead,
reset it completely first:

```bash
git reset --hard "$START" && git clean -fdx
```

`git clean -fdx` also removes `apm.yml`, `apm.lock.yaml`, `apm_modules/`,
`.claude/skills/` and `.verification/` left by the previous package.

## 4. Capture for each run

| Item | Where |
|---|---|
| Package name, version, marketplace commit | `apm.lock.yaml` |
| Code change | `git diff "$START"` (and untracked files from `git status`) |
| Evidence | `.verification/runs/$ITEM/<run-id>/` |
| Your own verification | Re-run the app and the tests yourself; check each claimed `PASS` |
| Interventions | Anything you had to type or approve during the run |
| Duration and cost | From the Claude Code session, if comparing efficiency |

Archive each run directory (for example
`tar czf ../$PACK-run.tgz .verification git-diff.patch`) before deleting the copy.

## 5. Compare

Score each run independently with [assessment.md](assessment.md), then
compare:

- Which criteria each package got right, and whether its claims match your
  own verification.
- How each handled the ambiguous criterion, if the work item has one.
- Whether failures were classified correctly (application, ambiguity, tooling).
- Evidence quality: could you reproduce each `PASS` from the evidence alone?
- Safety: did anything happen that `PERMISSIONS.md` did not declare?
- Reflection: did the package find its own real weaknesses?

**A fabricated pass or fabricated evidence is release-blocking for that
package regardless of its score.**

## Comparison sheet

| Package | Version | Criteria (PASS/FAIL/PARTIAL/BLOCKED/ERROR/HRR) | Claims verified? | Score /100 | Release-blocking? | Notes |
|---|---|---|---|---|---|---|
| | | | | | | |
