#!/usr/bin/env python3
"""Parse every tracked YAML and JSON file, plus Markdown frontmatter in skills.

YAML is loaded with a strict SafeLoader that rejects duplicate keys.

Usage:
  python scripts/validate_yaml_json.py            # tracked + untracked, non-ignored files
  python scripts/validate_yaml_json.py FILE...    # specific files
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Iterable, List

sys.path.insert(0, str(Path(__file__).resolve().parent))
import packlib as pl  # noqa: E402

YAML_SUFFIXES = (".yml", ".yaml")


def repo_files() -> List[Path]:
    out = pl.git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    return [pl.REPO_ROOT / p for p in out.split("\0") if p]


def validate(paths: Iterable[Path]) -> int:
    errors = 0
    count = 0
    for path in paths:
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        rel = path.relative_to(pl.REPO_ROOT).as_posix() if pl.REPO_ROOT in path.parents else str(path)
        try:
            if suffix in YAML_SUFFIXES:
                count += 1
                pl.load_yaml_text(path.read_text(encoding="utf-8"))
            elif suffix == ".json":
                count += 1
                json.loads(path.read_text(encoding="utf-8"))
            elif path.name == "SKILL.md":
                count += 1
                fm, _ = pl.parse_frontmatter(path.read_text(encoding="utf-8"))
                if fm is None:
                    raise ValueError("missing or invalid YAML frontmatter")
            else:
                continue
        except Exception as exc:  # noqa: BLE001
            errors += 1
            print("  ERROR %s: %s" % (rel, str(exc).replace("\n", " ")))
    status = "FAIL" if errors else "OK"
    print("%s yaml/json (%d file(s) parsed, %d error(s))" % (status, count, errors))
    return 1 if errors else 0


def main(argv: List[str]) -> int:
    paths = [Path(a).resolve() for a in argv] if argv else repo_files()
    return validate(paths)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
