#!/usr/bin/env bash
# Scaffold a participant delivery package from packages/_template.
#
# Usage:
#   ./scripts/create-pack.sh <participant-name> [--github <handle>] [--display-name "<name>"]
#
# Creates packages/<participant-name>-delivery-pack/. Never overwrites an
# existing directory, and rejects unsafe, reserved or duplicate names.
set -euo pipefail

# shellcheck source=scripts/lib.sh
. "$(dirname "${BASH_SOURCE[0]}")/lib.sh"

usage() {
  cat >&2 <<'EOF'
Usage: ./scripts/create-pack.sh <participant-name> [--github <handle>] [--display-name "<name>"]

  <participant-name>   lowercase letters, digits and single hyphens, 2-30 characters,
                       starting with a letter (for example: alice or maria-k)
  --github <handle>    your GitHub handle, without @ (default: <participant-name>)
  --display-name <n>   name shown as the package author (default: <participant-name>)
EOF
  exit 2
}

PARTICIPANT=""
GITHUB=""
DISPLAY=""
while [ $# -gt 0 ]; do
  case "$1" in
    -h|--help) usage ;;
    --github) [ $# -ge 2 ] || usage; GITHUB="$2"; shift 2 ;;
    --github=*) GITHUB="${1#*=}"; shift ;;
    --display-name) [ $# -ge 2 ] || usage; DISPLAY="$2"; shift 2 ;;
    --display-name=*) DISPLAY="${1#*=}"; shift ;;
    -*) echo "ERROR: unknown option: $1" >&2; usage ;;
    *) [ -z "$PARTICIPANT" ] || { echo "ERROR: only one participant name is allowed" >&2; usage; }
       PARTICIPANT="$1"; shift ;;
  esac
done
[ -n "$PARTICIPANT" ] || usage

# --- name safety ---------------------------------------------------------
if ! printf '%s' "$PARTICIPANT" | grep -Eq '^[a-z][a-z0-9]*(-[a-z0-9]+)*$'; then
  die "participant name '$PARTICIPANT' is not allowed: use lowercase letters, digits and single hyphens, starting with a letter"
fi
if [ "${#PARTICIPANT}" -lt 2 ] || [ "${#PARTICIPANT}" -gt 30 ]; then
  die "participant name must be 2-30 characters long"
fi
case "$PARTICIPANT" in
  template|example|test|tests|marketplace|apm|admin|maintainer|maintainers|deliver-item|*-delivery-pack|delivery-pack)
    die "participant name '$PARTICIPANT' is reserved" ;;
esac

GITHUB="${GITHUB:-$PARTICIPANT}"
if ! printf '%s' "$GITHUB" | grep -Eq '^[A-Za-z0-9]([A-Za-z0-9-]{0,38})$'; then
  die "GitHub handle '$GITHUB' is not valid (letters, digits and hyphens, no @)"
fi
DISPLAY="${DISPLAY:-$PARTICIPANT}"
if ! printf '%s' "$DISPLAY" | grep -Eq "^[A-Za-z0-9][A-Za-z0-9 .'-]{0,59}$"; then
  die "display name may contain letters, digits, spaces, . ' and - (max 60 characters)"
fi

PACK="${PARTICIPANT}-delivery-pack"
TEMPLATE="$REPO_ROOT/packages/_template"
TARGET="$REPO_ROOT/packages/$PACK"
[ -d "$TEMPLATE" ] || die "template not found at packages/_template"

# --- duplicate detection -------------------------------------------------
if [ -e "$TARGET" ] || [ -L "$TARGET" ]; then
  die "packages/$PACK already exists; refusing to overwrite it"
fi
lower_pack="$(printf '%s' "$PACK" | tr '[:upper:]' '[:lower:]')"
for existing in "$REPO_ROOT"/packages/*/; do
  existing_name="$(basename "$existing")"
  if [ "$(printf '%s' "$existing_name" | tr '[:upper:]' '[:lower:]')" = "$lower_pack" ]; then
    die "packages/$existing_name already exists (names are case-insensitive); refusing to overwrite it"
  fi
  if [ -f "$existing/apm.yml" ] && grep -Eq "^name:[[:space:]]*['\"]?${PACK}['\"]?[[:space:]]*$" "$existing/apm.yml"; then
    die "packages/$existing_name already declares the package name $PACK"
  fi
done

# --- build in a staging directory, then claim the target atomically ------
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
cp -R "$TEMPLATE/." "$STAGE/"

TODAY="$(date -u +%Y-%m-%d)"
escape_sed() { printf '%s' "$1" | sed -e 's/[\/&|]/\\&/g'; }
S_PACK="$(escape_sed "$PACK")"
S_DISPLAY="$(escape_sed "$DISPLAY")"
S_GITHUB="$(escape_sed "$GITHUB")"
S_TODAY="$(escape_sed "$TODAY")"

while IFS= read -r -d '' file; do
  sed -e "s|__PACK_NAME__|$S_PACK|g" \
      -e "s|__PARTICIPANT__|$S_DISPLAY|g" \
      -e "s|__OWNER_GITHUB__|$S_GITHUB|g" \
      -e "s|__CREATED_DATE__|$S_TODAY|g" \
      "$file" > "$file.tmp"
  mv "$file.tmp" "$file"
done < <(find "$STAGE" -type f -print0)

if grep -rqE '__(PACK_NAME|PARTICIPANT|OWNER_GITHUB|CREATED_DATE)__' "$STAGE"; then
  die "internal error: template placeholders were left unreplaced"
fi
find "$STAGE" -type f -name '*.sh' -exec chmod +x {} +

# mkdir fails if another process created the directory since the check above.
mkdir "$TARGET" 2>/dev/null || die "packages/$PACK appeared while scaffolding; refusing to overwrite it"
cp -R "$STAGE/." "$TARGET/"

cat <<EOF
Created packages/$PACK

Owner:  $DISPLAY (@$GITHUB)   <- check this is your GitHub handle
Skill:  packages/$PACK/.apm/skills/deliver-item/SKILL.md

Next steps:
  1. Register the package in the marketplace (regenerates apm.yml and
     .claude-plugin/marketplace.json):
       make sync
  2. Design and implement /deliver-item. Search for TODO(participant):
       grep -rn "TODO(participant)" packages/$PACK
  3. Fill in README.md, PERMISSIONS.md and CHANGELOG.md, and add tests or
     fixtures under tests/.
  4. Validate and run the clean-install smoke test:
       make validate-pack PACK=$PACK
       make test-install PACK=$PACK
  5. Install into a clean clone of island-hopper and run it:
       cd ../island-hopper
       apm install ../apm-marketplace/packages/$PACK --target claude
       claude    # then: /deliver-item TRIP-001
  6. Review the report in .verification/runs/TRIP-001/<run-id>/, reflect on
     the package's weaknesses, and open a pull request that changes only
     packages/$PACK plus the regenerated marketplace files.

See docs/participant-guide.md for the full exercise.
EOF
