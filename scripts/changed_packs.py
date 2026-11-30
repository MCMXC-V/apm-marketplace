#!/usr/bin/env python3
"""List package directories changed between a base ref and HEAD.

Usage:
  python scripts/changed_packs.py --base origin/main [--json] [--existing-only]
  python scripts/changed_packs.py --all [--json]

Prints one directory name per line (or a JSON array with --json). Packages
deleted in the change are included unless --existing-only is given.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).resolve().parent))
import packlib as pl  # noqa: E402


def changed_files(base: str, head: str = "HEAD") -> List[str]:
    merge_base = pl.git("merge-base", base, head).strip()
    out = pl.git("diff", "--name-only", "--no-renames", merge_base, head)
    return [line.strip() for line in out.splitlines() if line.strip()]


def changed_packages(files: List[str]) -> List[str]:
    names = set()
    for f in files:
        parts = f.split("/")
        if len(parts) >= 3 and parts[0] == "packages":
            names.add(parts[1])
    return sorted(names)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base")
    ap.add_argument("--head", default="HEAD")
    ap.add_argument("--all", action="store_true", help="list every package directory (no diff)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--existing-only", action="store_true")
    args = ap.parse_args(argv)
    if args.all == bool(args.base):
        ap.error("give exactly one of --base or --all")
    if args.all:
        packs = [p.name for p in pl.package_dirs(include_template=True)]
    else:
        packs = changed_packages(changed_files(args.base, args.head))
    if args.existing_only:
        packs = [p for p in packs if (pl.PACKAGES_DIR / p / "apm.yml").is_file()]
    if args.json:
        print(json.dumps(packs))
    else:
        for p in packs:
            print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
