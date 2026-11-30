#!/usr/bin/env bash
# Repository-wide static validation (what `make validate` runs):
#   YAML/JSON parsing, secret scan, every package against the contract,
#   and the marketplace metadata / stale-artifact checks.
set -euo pipefail
# shellcheck source=scripts/lib.sh
. "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
PY="$(find_python)" || die "Python 3.8+ is required"
cd "$REPO_ROOT"

status=0
section() { echo; echo "######## $*"; }

section "YAML and JSON"
"$PY" scripts/validate_yaml_json.py || status=1
section "Secret scan"
"$PY" scripts/scan_secrets.py || status=1
section "Packages"
"$PY" scripts/validate_pack.py --all || status=1
section "Marketplace"
bash scripts/marketplace-check.sh || status=1

echo
if [ "$status" -eq 0 ]; then echo "VALIDATE PASS"; else echo "VALIDATE FAIL"; fi
exit "$status"
