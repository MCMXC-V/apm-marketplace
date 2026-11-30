#!/usr/bin/env bash
# Install one package into clean consumer repositories and confirm that
# /deliver-item is deployed where Claude Code discovers skills.
#
# Usage: scripts/test-install.sh <package-name> [--path-only]
#
# Two installs, each into a fresh empty git repository with a throwaway
# APM_HOME (your own APM config and registered marketplaces are untouched):
#   A. by local path:     apm install <repo>/packages/<pack> --target claude
#   B. via marketplace:   apm marketplace add <repo>/apm.yml --name apm-marketplace-local --offline
#                         apm install <pack>@apm-marketplace-local --target claude
# --path-only skips B (B needs the package to be listed; run `make sync` first).
#
# For each install it checks:
#   - .claude/skills/deliver-item/SKILL.md exists, with name: deliver-item and a description
#   - apm.lock.yaml records the file and `apm view --file` attributes it to the package
#   - `apm audit --ci` passes (lockfile, drift and hidden-Unicode checks)
#   - nothing was deployed outside .claude/, apm_modules/, .apm-local/ and APM's own files
set -euo pipefail
# shellcheck source=scripts/lib.sh
. "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
require_cmd apm
require_cmd git

PACK="${1:-}"
MODE="${2:-}"
[ -n "$PACK" ] || { echo "Usage: scripts/test-install.sh <package-name> [--path-only]" >&2; exit 2; }
case "$PACK" in */*|*\\*|.|..|_template) die "invalid package '$PACK' (use a directory name under packages/; _template is tested via create-pack)";; esac
PACK_DIR="$REPO_ROOT/packages/$PACK"
[ -f "$PACK_DIR/apm.yml" ] || die "packages/$PACK/apm.yml not found"

SKILL=".claude/skills/deliver-item/SKILL.md"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
export APM_HOME="$WORK/apm-home"
status=0

check_consumer() {
  local label="$1"
  local ok=1
  if [ -f "$SKILL" ]; then
    echo "  [ok] $SKILL deployed"
  else
    echo "  [FAIL] $SKILL not deployed"; ok=0
  fi
  if [ -f "$SKILL" ] && grep -Eq '^name:[[:space:]]*deliver-item[[:space:]]*$' "$SKILL" && grep -Eq '^description:[[:space:]]*[^[:space:]]' "$SKILL"; then
    echo "  [ok] frontmatter declares name: deliver-item with a description (discoverable as /deliver-item)"
  else
    echo "  [FAIL] frontmatter is missing name: deliver-item or a description"; ok=0
  fi
  if [ -f apm.lock.yaml ] && grep -q 'deliver-item/SKILL.md' apm.lock.yaml; then
    echo "  [ok] apm.lock.yaml records the skill"
  else
    echo "  [FAIL] apm.lock.yaml does not record the skill"; ok=0
  fi
  local owner
  if owner="$(apm view --file "$SKILL" 2>&1)" && printf '%s' "$owner" | grep -q "$PACK"; then
    echo "  [ok] apm view --file attributes the skill to $PACK"
  else
    echo "  [FAIL] apm view --file did not attribute the skill to $PACK:"; printf '%s\n' "$owner" | sed 's/^/      /'; ok=0
  fi
  if apm audit --ci >"$WORK/audit-$label.log" 2>&1; then
    echo "  [ok] apm audit --ci passed"
  else
    echo "  [FAIL] apm audit --ci failed:"; tail -n 20 "$WORK/audit-$label.log" | sed 's/^/      /'; ok=0
  fi
  local unexpected
  unexpected="$(git status --porcelain --untracked-files=all \
    | sed 's/^...//' \
    | grep -Ev '^(\.claude/|apm_modules/|\.apm-local/|apm\.yml$|apm\.lock\.yaml$|\.gitignore$)' || true)"
  if [ -z "$unexpected" ]; then
    echo "  [ok] nothing deployed outside .claude/ and APM's own files"
  else
    echo "  [FAIL] unexpected files written to the consumer:"; printf '%s\n' "$unexpected" | sed 's/^/      /'; ok=0
  fi
  [ "$ok" -eq 1 ]
}

new_consumer() {
  local dir="$WORK/$1"
  mkdir -p "$dir"
  cd "$dir"
  git init -q
}

echo "== A. install packages/$PACK by local path into a clean consumer"
new_consumer path-consumer
if apm install "$PACK_DIR" --target claude >"$WORK/install-path.log" 2>&1; then
  echo "  [ok] apm install $PACK_DIR --target claude"
  check_consumer path || status=1
else
  echo "  [FAIL] apm install exited non-zero:"; tail -n 20 "$WORK/install-path.log" | sed 's/^/      /'
  status=1
fi

if [ "$MODE" != "--path-only" ]; then
  echo "== B. install $PACK@apm-marketplace-local through the marketplace into a clean consumer"
  new_consumer marketplace-consumer
  if ! apm marketplace add "$REPO_ROOT/apm.yml" --name apm-marketplace-local --offline >"$WORK/mk-add.log" 2>&1; then
    echo "  [FAIL] apm marketplace add failed:"; tail -n 20 "$WORK/mk-add.log" | sed 's/^/      /'; status=1
  elif apm install "$PACK@apm-marketplace-local" --target claude >"$WORK/install-mk.log" 2>&1; then
    echo "  [ok] apm install $PACK@apm-marketplace-local --target claude"
    check_consumer marketplace || status=1
  else
    echo "  [FAIL] apm install $PACK@apm-marketplace-local failed (is it listed? run make sync):"
    tail -n 20 "$WORK/install-mk.log" | sed 's/^/      /'
    status=1
  fi
fi

echo
if [ "$status" -eq 0 ]; then echo "TEST-INSTALL PASS: $PACK"; else echo "TEST-INSTALL FAIL: $PACK"; fi
exit "$status"
