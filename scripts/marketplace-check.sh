#!/usr/bin/env bash
# Validate marketplace metadata and detect stale generated artifacts.
#
#   1. Repository rules for apm.yml and marketplace.json (validate_marketplace.py)
#   2. Entries match packages/ (sync_marketplace.py --check)
#   3. apm marketplace check --offline          entries resolvable
#   4. apm pack --check-versions --dry-run      per_package versions agree
#   5. apm pack --check-clean --offline         committed marketplace.json is not stale
#   6. apm marketplace add/validate/browse      consumer view, in a throwaway APM_HOME
set -euo pipefail
# shellcheck source=scripts/lib.sh
. "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
require_cmd apm
PY="$(find_python)" || die "Python 3.8+ is required"
cd "$REPO_ROOT"

status=0
step() { echo; echo "== $*"; }
run_step() {
  if "$@"; then echo "-- ok: $*"; else echo "-- FAILED: $*"; status=1; fi
}

step "repository marketplace rules"
run_step "$PY" scripts/validate_marketplace.py
step "entries match packages/"
run_step "$PY" scripts/sync_marketplace.py --check
step "apm marketplace check --offline"
run_step apm marketplace check --offline
step "apm pack --check-versions --dry-run --offline"
run_step apm pack --check-versions --dry-run --offline
step "apm pack --check-clean --offline (stale generated artifacts)"
run_step apm pack --check-clean --offline

step "consumer view: apm marketplace add ./apm.yml / validate / browse (isolated APM_HOME)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
export APM_HOME="$WORK/apm-home"
run_step apm marketplace add ./apm.yml --name apm-marketplace-local --offline
run_step apm marketplace validate apm-marketplace-local
run_step apm marketplace browse apm-marketplace-local --offline

echo
if [ "$status" -eq 0 ]; then echo "MARKETPLACE-CHECK PASS"; else echo "MARKETPLACE-CHECK FAIL"; fi
exit "$status"
