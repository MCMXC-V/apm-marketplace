# Shared shell helpers. Source from other scripts: . "$(dirname "$0")/lib.sh"
# shellcheck shell=bash

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export REPO_ROOT

die() { echo "ERROR: $*" >&2; exit 1; }

# Print the command to run Python 3.8+ (python3 on Linux/macOS; python on
# Windows, where python3 may be a Microsoft Store stub).
find_python() {
  local candidate
  for candidate in python3 python; do
    if command -v "$candidate" >/dev/null 2>&1 \
      && "$candidate" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' >/dev/null 2>&1; then
      echo "$candidate"
      return 0
    fi
  done
  return 1
}

require_cmd() {
  command -v "$1" >/dev/null 2>&1 || { echo "ERROR: '$1' is required but not on PATH" >&2; exit 2; }
}
