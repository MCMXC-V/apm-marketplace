#!/usr/bin/env bash
# Checks that the fixture report has the sections and result states the
# example skill promises to write. A real package would test its own report
# output in a similar, but richer, way.
set -euo pipefail
FIXTURE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/fixtures/expected-report.md"
STATES='PASS|FAIL|PARTIAL|BLOCKED|ERROR|HUMAN_REVIEW_REQUIRED'
fail() { echo "CHECK-REPORT FAIL: $*" >&2; exit 1; }

for heading in '## Acceptance criteria' '## Changed files' '## Commands executed' '## Failure classification'; do
  grep -qxF "$heading" "$FIXTURE" || fail "missing heading: $heading"
done
grep -Eq "^- Overall result: ($STATES)$" "$FIXTURE" || fail "overall result is not a known state"
# Every criteria row (table rows after the header separator) must carry a known state.
rows=$(awk '/^## Acceptance criteria/{f=1;next} /^## /{f=0} f && /^\|/' "$FIXTURE" | tail -n +3)
[ -n "$rows" ] || fail "no criteria rows"
while IFS= read -r row; do
  echo "$row" | grep -Eq "\| ($STATES) \|" || fail "row without a known state: $row"
done <<< "$rows"
echo "CHECK-REPORT PASS"
