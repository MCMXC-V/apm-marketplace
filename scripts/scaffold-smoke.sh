#!/usr/bin/env bash
# End-to-end check of the participant workflow, in a throwaway copy of the
# repository so your working tree is never touched:
#
#   create-pack.sh -> make sync -> validate-pack -> marketplace-check -> test-install
#
# Usage: scripts/scaffold-smoke.sh [participant-name]   (default: smoke-test)
set -euo pipefail
# shellcheck source=scripts/lib.sh
. "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
require_cmd apm
require_cmd git
PY="$(find_python)" || die "Python 3.8+ is required"

PARTICIPANT="${1:-smoke-test}"
PACK="$PARTICIPANT-delivery-pack"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
COPY="$WORK/apm-marketplace"
mkdir -p "$COPY"

echo "== copy repository (tracked and untracked, non-ignored files) to a temporary directory"
(cd "$REPO_ROOT" && git ls-files -z --cached --others --exclude-standard \
  | while IFS= read -r -d '' f; do [ -e "$f" ] && printf '%s\0' "$f"; done \
  | tar --null -T - -cf -) | (cd "$COPY" && tar -xf -)
cd "$COPY"
git init -q
git add -A
git -c user.name=scaffold-smoke -c user.email=scaffold-smoke@invalid commit -qm "snapshot" --no-verify

echo "== ./scripts/create-pack.sh $PARTICIPANT"
bash scripts/create-pack.sh "$PARTICIPANT" --github "$PARTICIPANT"

echo "== create-pack refuses to overwrite"
if bash scripts/create-pack.sh "$PARTICIPANT" >/dev/null 2>&1; then
  die "create-pack.sh overwrote or re-created an existing package"
fi
echo "  [ok] second run rejected"

echo "== sync marketplace"
"$PY" scripts/sync_marketplace.py

echo "== validate packages/$PACK"
"$PY" scripts/validate_pack.py "$PACK"

echo "== submission mode must reject the unfinished scaffold"
if "$PY" scripts/validate_pack.py "$PACK" --submission --no-apm >/dev/null; then
  die "submission validation accepted a scaffold with TODO(participant) markers"
fi
echo "  [ok] TODO markers block submission"

echo "== marketplace check"
bash scripts/marketplace-check.sh >"$WORK/marketplace-check.log" 2>&1 || { cat "$WORK/marketplace-check.log"; die "marketplace check failed"; }
echo "  [ok] marketplace check passed"

echo "== package's own smoke test"
bash "packages/$PACK/tests/smoke-install.sh"

echo "== clean-consumer install"
bash scripts/test-install.sh "$PACK"

echo
echo "SCAFFOLD-SMOKE PASS: $PACK"
