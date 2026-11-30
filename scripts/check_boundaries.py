#!/usr/bin/env python3
"""Enforce package ownership boundaries for a change (pull request).

Rules for a change that touches a participant package (any packages/<dir>
other than _template and example-delivery-pack):
  1. Exactly one participant package directory may change.
  2. No other package directory (including _template and the example) may change.
  3. Shared files may not change, except the generated marketplace files
     apm.yml and .claude-plugin/marketplace.json, and only in the entry for
     that package (staleness itself is checked by marketplace-check).
  4. If --author is given and differs from x-delivery-pack.owner.github, a
     warning asks for maintainer review.

A change touching only shared files, _template or the example is a
maintainer change and is accepted here; CODEOWNERS review governs it.

Usage:
  python scripts/check_boundaries.py --base origin/main [--head HEAD] [--author <login>]
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path
from typing import Any, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import packlib as pl  # noqa: E402
from changed_packs import changed_files, changed_packages  # noqa: E402

MAINTAINER_PACKAGES = {pl.TEMPLATE_DIR_NAME, pl.EXAMPLE_PACK}
GENERATED = {"apm.yml", pl.MARKETPLACE_JSON_REL.as_posix()}


def _show(ref: str, path: str) -> Optional[str]:
    try:
        return pl.git("show", "%s:%s" % (ref, path))
    except RuntimeError:
        return None


def _without_entry(entries: Any, name: str) -> List[Any]:
    return [e for e in (entries or []) if not (isinstance(e, dict) and e.get("name") == name)]


def apm_yml_only_touches(base: str, head: str, pack_name: str) -> Optional[str]:
    """Return an error string if apm.yml changed outside pack_name's entry."""
    old, new = _show(base, "apm.yml"), _show(head, "apm.yml")
    if old is None or new is None:
        return "apm.yml was added or deleted"
    a, b = pl.load_yaml_text(old) or {}, pl.load_yaml_text(new) or {}
    a2, b2 = copy.deepcopy(a), copy.deepcopy(b)
    pa = (a2.get("marketplace") or {}).pop("packages", None)
    pb = (b2.get("marketplace") or {}).pop("packages", None)
    if a2 != b2:
        return "apm.yml changed outside marketplace.packages"
    if _without_entry(pa, pack_name) != _without_entry(pb, pack_name):
        return "apm.yml marketplace.packages changed for packages other than %s" % pack_name
    return None


def marketplace_json_only_touches(base: str, head: str, pack_name: str) -> Optional[str]:
    rel = pl.MARKETPLACE_JSON_REL.as_posix()
    old, new = _show(base, rel), _show(head, rel)
    if old is None or new is None:
        return "%s was added or deleted" % rel
    a, b = json.loads(old), json.loads(new)
    pa, pb = a.pop("plugins", []), b.pop("plugins", [])
    if a != b:
        return "%s changed outside its plugins list" % rel
    if _without_entry(pa, pack_name) != _without_entry(pb, pack_name):
        return "%s plugins changed for packages other than %s" % (rel, pack_name)
    return None


def check(base: str, head: str, author: Optional[str]) -> pl.Report:
    rep = pl.Report("boundaries")
    files = changed_files(base, head)
    packs = changed_packages(files)
    participant = [p for p in packs if p not in MAINTAINER_PACKAGES]
    shared = [f for f in files if not (f.startswith("packages/") and len(f.split("/")) >= 3)]

    print("changed files: %d; packages: %s; shared: %s" % (len(files), packs or "none", shared or "none"))
    if not participant:
        print("maintainer change (no participant package touched); CODEOWNERS review applies")
        return rep

    if len(participant) > 1:
        rep.error("a package pull request may change only one participant package; this change touches %s" % participant)
    others = [p for p in packs if p in MAINTAINER_PACKAGES]
    if others:
        rep.error("participant package changes must not modify %s (maintainer-owned)" % others)
    for f in shared:
        if f not in GENERATED:
            rep.error("participant package changes must not modify shared file %s; open a separate pull request" % f)

    if len(participant) == 1:
        pack_dir = participant[0]
        manifest = pl.PACKAGES_DIR / pack_dir / "apm.yml"
        pack_name = pack_dir
        owner = None
        if manifest.is_file():
            m = pl.load_yaml_file(manifest) or {}
            pack_name = m.get("name", pack_dir)
            owner = ((m.get("x-delivery-pack") or {}).get("owner") or {}).get("github")
        if "apm.yml" in shared:
            err = apm_yml_only_touches(base, head, pack_name)
            if err:
                rep.error(err)
        if pl.MARKETPLACE_JSON_REL.as_posix() in shared:
            err = marketplace_json_only_touches(base, head, pack_name)
            if err:
                rep.error(err)
        if author and owner and author.lower() != str(owner).lower():
            rep.warn("pull request author @%s is not the package owner @%s; a maintainer must confirm this is intended" % (author, owner))
    return rep


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True)
    ap.add_argument("--head", default="HEAD")
    ap.add_argument("--author")
    args = ap.parse_args(argv)
    rep = check(args.base, args.head, args.author)
    rep.print()
    return 0 if rep.ok else 1


if __name__ == "__main__":
    sys.exit(main())
