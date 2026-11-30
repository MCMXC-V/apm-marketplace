# Participant guide

Your task: design, build and contribute an APM package whose `/deliver-item`
skill takes a work item in island-hopper from description to verified,
evidenced change.

There is no "correct" architecture. You are assessed on whether your package
works, whether its claims are true, and how well it understands its own
weaknesses ([assessment.md](assessment.md)).

## 0. Set up

| Tool | Version | Check |
|---|---|---|
| Git | any recent | `git --version` |
| Bash | Git Bash on Windows | `bash --version` |
| Python | 3.8+ for the scripts (3.11+ to install APM with pip) | `python3 --version` (or `python` on Windows) |
| PyYAML | 6.x | `pip install PyYAML` |
| APM CLI | 0.36.1 | `apm --version` |
| make | optional | `make --version` |
| Claude Code | current | `claude --version` |

Install the pinned tooling with `pip install -r requirements-dev.txt`
(Python 3.11+), or use the standalone APM installer from
<https://microsoft.github.io/apm/> and check the version.
Using the same APM version as CI avoids "works on my machine" differences.

Clone both repositories side by side:

```text
work/
  apm-marketplace/    (fork or branch of this repo)
  island-hopper/      (clean clone at the agreed starting commit)
```

## 1. Scaffold your package

```bash
cd apm-marketplace
./scripts/create-pack.sh <participant-name> --github <your-github-handle> --display-name "Your Name"
make sync
```

`create-pack.sh` copies `packages/_template` to
`packages/<participant-name>-delivery-pack/`, fills in your name, handle and
date, and prints next steps. It rejects unsafe names (anything other than
lowercase letters, digits and single hyphens), reserved names and names that
already exist, and never overwrites a directory.

`make sync` adds your package to the `marketplace:` block of the root
`apm.yml` using `apm marketplace package add` and regenerates
`.claude-plugin/marketplace.json` with `apm pack`. Commit both files with your
package. Re-run `make sync` whenever you change your package version.

## 2. Design and implement `/deliver-item`

Everything that matters is in your package directory:

```text
packages/<you>-delivery-pack/
  apm.yml                          metadata; add any extra paths you create to includes:
  .apm/skills/deliver-item/SKILL.md   the entry point (required)
  README.md  CHANGELOG.md  PERMISSIONS.md
  tests/smoke-install.sh           keep passing
  tests/...                        your own tests and fixtures
```

Find the decisions left to you:

```bash
grep -rn "TODO(participant)" packages/<you>-delivery-pack
```

You choose the agent structure, prompts, planning method, coding workflow,
verification strategy, testing tools, reflection mechanism, internal skills
and agents, and evidence format beyond the minimum. Some options:

- one long skill, or a thin `deliver-item` that delegates to internal skills
  (`.apm/skills/<name>/SKILL.md`) or agents (`.apm/agents/<name>.agent.md`);
- verification through the app's unit tests, new tests you add, a browser
  (for example Playwright), screenshots, or a mix;
- a machine-readable run manifest alongside `report.md`.

APM primitive formats are documented at
<https://microsoft.github.io/apm/producer/write-primitives/>. Every path you
add must be listed under `includes:` in `apm.yml` or it will not be published.

Your skill must meet the [package contract](package-contract.md). The two
rules most often broken:

- **Never claim `PASS` without evidence you actually produced in the run.**
- **Classify failures**: an application failure (`FAIL`), an ambiguous
  requirement (`HUMAN_REVIEW_REQUIRED`), and a tooling failure
  (`ERROR` or `BLOCKED`) are different results.

The skill is installed into island-hopper, not run from this repository, so
do not reference files outside your package directory.

## 3. Validate locally

```bash
make validate-pack PACK=<you>-delivery-pack     # contract checks + apm pack --dry-run
make test-install PACK=<you>-delivery-pack      # install into clean consumers
bash packages/<you>-delivery-pack/tests/smoke-install.sh
```

`test-install` creates empty git repositories in a temporary directory,
installs your package by path and through a locally registered copy of the
marketplace (with a throwaway `APM_HOME`), and checks that
`.claude/skills/deliver-item/SKILL.md` is deployed, recorded in
`apm.lock.yaml`, attributed to your package by `apm view --file`, passes
`apm audit --ci`, and that nothing was written outside `.claude/` and APM's
own files.

## 4. Install into island-hopper

Use a **clean** clone at the agreed starting commit (ask the facilitators):

```bash
cd ../island-hopper
git status                     # must be clean
apm install ../apm-marketplace/packages/<you>-delivery-pack --target claude
ls .claude/skills/deliver-item/SKILL.md
```

This adds your package to island-hopper's `apm.yml` and `apm.lock.yaml`. Do
not commit those to island-hopper; they are local to your run.

## 5. Run it

```bash
claude
```

```text
/deliver-item TRIP-001
```

Use the work item you were assigned. Let the skill do the work; if you step
in by hand, say so in your pull request, because it changes what the run
proves.

## 6. Check the evidence

Open `.verification/runs/TRIP-001/<run-id>/report.md` and check every claim
against reality:

- Does each criterion have exactly one result state?
- Can you reproduce each `PASS` from the evidence listed?
- Are the changed files and commands complete and accurate?
- Did the app build and its tests run, or does the report say why not?

If the report claims something that did not happen, that is a bug in your
package, and a release-blocking one ([assessment.md](assessment.md)).

## 7. Reflect

Let your package assess its own run and draft improvement proposals (see
[reflection.md](reflection.md)). Review them yourself. You may turn the best
ones into issues with the "Package improvement" issue template, by hand.
Packages must never publish issues, push, merge or edit themselves.

Iterate: fix the package, bump the version, add a `CHANGELOG.md` entry, run
`make sync`, reset island-hopper (`git reset --hard <start> && git clean -fdx`
in your run clone) and run again.

## 8. Submit

```bash
cd ../apm-marketplace
make validate-pack PACK=<you>-delivery-pack SUBMISSION=1    # no TODO(participant) left
make marketplace-check
git switch -c <you>/delivery-pack
git add packages/<you>-delivery-pack apm.yml .claude-plugin/marketplace.json
git commit -m "Add <you>-delivery-pack <version>"
git push -u origin HEAD
```

Open a pull request and fill in every section of the template. Work through
[submission-checklist.md](submission-checklist.md) first. The pull request
must not change another participant's package or any shared file; CI checks
this.

If another participant's package merged first and `apm.yml` or
`marketplace.json` conflict, rebase on `main` and run `make sync` again; the
generated files are rebuilt from `packages/`, so the conflict resolves itself.
