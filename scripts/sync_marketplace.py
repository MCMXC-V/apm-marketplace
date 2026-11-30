#!/usr/bin/env python3
"""Keep the root apm.yml marketplace entries in step with packages/.

Every directory under packages/ except _template gets one entry with
source ./packages/<dir> and the version from its own apm.yml. Changes are made
with the APM CLI (`apm marketplace package add|set|remove`), then `apm pack`
regenerates .claude-plugin/marketplace.json.

Usage:
  python scripts/sync_marketplace.py           # apply changes and regenerate
  python scripts/sync_marketplace.py --check   # report drift, change nothing

Exit codes: 0 in sync (or synced), 1 drift found with --check or a command
failed, 2 environment error.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import packlib as pl  # noqa: E402


def desired_entries() -> Dict[str, Tuple[str, str]]:
    """name -> (source, version) for every package directory."""
    out: Dict[str, Tuple[str, str]] = {}
    for pack in pl.package_dirs():
        manifest_path = pack / "apm.yml"
        if not manifest_path.is_file():
            continue
        m = pl.load_yaml_file(manifest_path) or {}
        name = m.get("name") if isinstance(m, dict) else None
        version = m.get("version") if isinstance(m, dict) else None
        if isinstance(name, str) and isinstance(version, str):
            out[name] = ("./packages/%s" % pack.name, version)
    return out


def current_entries() -> Dict[str, Tuple[str, str]]:
    root = pl.load_yaml_file(pl.REPO_ROOT / "apm.yml") or {}
    entries = ((root.get("marketplace") or {}).get("packages")) or []
    out: Dict[str, Tuple[str, str]] = {}
    for e in entries:
        if isinstance(e, dict) and isinstance(e.get("name"), str):
            out[e["name"]] = (str(e.get("source", "")), str(e.get("version", "")))
    return out


def plan() -> List[List[str]]:
    want, have = desired_entries(), current_entries()
    cmds: List[List[str]] = []
    for name, (source, _) in sorted(have.items()):
        if source.startswith("./packages/") and (name not in want or want[name][0] != source):
            cmds.append(["marketplace", "package", "remove", name, "--yes"])
    for name, (source, version) in sorted(want.items()):
        if name not in have or have[name][0] != source:
            cmds.append(["marketplace", "package", "add", source, "--name", name, "--version", version, "--no-verify"])
        elif have[name][1] != version:
            cmds.append(["marketplace", "package", "set", name, "--version", version])
    return cmds


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="report drift without changing files")
    args = ap.parse_args(argv)

    cmds = plan()
    if args.check:
        if cmds:
            print("FAIL marketplace entries are out of date with packages/. Run `make sync`. Pending changes:")
            for c in cmds:
                print("  apm " + " ".join(c))
            return 1
        print("OK marketplace entries match packages/ (%d package(s))" % len(desired_entries()))
        return 0

    apm = shutil.which("apm")
    if not apm:
        print("ERROR: apm CLI not found on PATH", file=sys.stderr)
        return 2
    for c in cmds:
        print("+ apm " + " ".join(c))
        proc = pl.run([apm, *c], cwd=pl.REPO_ROOT)
        print(proc.stdout.rstrip())
        if proc.returncode != 0:
            return 1
    print("+ apm pack --offline")
    proc = pl.run([apm, "pack", "--offline"], cwd=pl.REPO_ROOT)
    print(proc.stdout.rstrip())
    if proc.returncode != 0:
        return 1
    print("OK marketplace synced (%d change(s))" % len(cmds))
    return 0


if __name__ == "__main__":
    sys.exit(main())
