#!/usr/bin/env bash
# Clean-consumer installation smoke test for this package.
#
# Creates an empty git repository in a temporary directory, installs this
# package into it with the APM CLI for the Claude Code target, and checks that
# /deliver-item was deployed and recorded in the lockfile. Uses a throwaway
# APM_HOME so your own APM configuration and marketplaces are untouched.
#
# Usage: bash tests/smoke-install.sh        (from anywhere)
set -euo pipefail

PACK_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL_PATH=".claude/skills/deliver-item/SKILL.md"

fail() { echo "SMOKE-INSTALL FAIL: $*" >&2; exit 1; }

command -v apm >/dev/null 2>&1 || { echo "SMOKE-INSTALL ERROR: apm is not on PATH" >&2; exit 2; }
command -v git >/dev/null 2>&1 || { echo "SMOKE-INSTALL ERROR: git is not on PATH" >&2; exit 2; }

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
export APM_HOME="$WORK/apm-home"
CONSUMER="$WORK/consumer"
mkdir -p "$CONSUMER"
cd "$CONSUMER"
git init -q

echo "+ apm install $PACK_DIR --target claude"
apm install "$PACK_DIR" --target claude || fail "apm install exited non-zero"

[ -f "$SKILL_PATH" ] || fail "$SKILL_PATH was not deployed"
grep -Eq '^name:[[:space:]]*deliver-item[[:space:]]*$' "$SKILL_PATH" \
  || fail "$SKILL_PATH does not declare name: deliver-item"
[ -f apm.lock.yaml ] || fail "apm.lock.yaml was not written"
grep -q 'deliver-item/SKILL.md' apm.lock.yaml || fail "lockfile does not record the deployed skill"

echo "+ apm audit --ci"
apm audit --ci || fail "apm audit --ci reported violations"

echo "SMOKE-INSTALL PASS: /deliver-item deployed to $SKILL_PATH"
