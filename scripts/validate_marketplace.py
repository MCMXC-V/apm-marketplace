#!/usr/bin/env python3
"""Validate the marketplace metadata in the root apm.yml and the generated
.claude-plugin/marketplace.json.

Checks performed here (no network):
  - root apm.yml parses, has a marketplace block with owner, per_package
    versioning and a claude output
  - package names are unique (case-insensitive) and every entry points at an
    existing ./packages/<dir> whose apm.yml name and version match
  - every package directory (except _template) is listed exactly once
  - _template is never listed
  - the generated marketplace.json exists and lists the same packages

APM's own checks (`apm marketplace check --offline`, `apm pack --check-versions`,
`apm pack --check-clean`) are run by scripts/marketplace-check.sh.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Dict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import packlib as pl  # noqa: E402


def main() -> int:
    rep = pl.Report("marketplace")
    try:
        root = pl.load_yaml_file(pl.REPO_ROOT / "apm.yml")
    except Exception as exc:  # noqa: BLE001
        rep.error("apm.yml is not valid YAML: %s" % exc)
        rep.print()
        return 1
    mk = (root or {}).get("marketplace")
    if not isinstance(mk, dict):
        rep.error("apm.yml has no marketplace block")
        rep.print()
        return 1
    if root.get("name") != "apm-marketplace":
        rep.error("apm.yml name must be apm-marketplace")
    owner = mk.get("owner") or {}
    if not isinstance(owner, dict) or not owner.get("name"):
        rep.error("marketplace.owner.name is required")
    if (mk.get("versioning") or {}).get("strategy") != "per_package":
        rep.error("marketplace.versioning.strategy must be per_package (participants version independently)")
    if "claude" not in (mk.get("outputs") or {}):
        rep.error("marketplace.outputs must include claude")

    entries = mk.get("packages") or []
    seen: Dict[str, str] = {}
    listed_dirs = set()
    for e in entries:
        if not isinstance(e, dict):
            rep.error("marketplace.packages entries must be mappings")
            continue
        name, source, version = e.get("name"), str(e.get("source", "")), e.get("version")
        if not isinstance(name, str) or not pl.NAME_RE.match(name):
            rep.error("entry name %r is not a valid package name" % (name,))
            continue
        key = name.lower()
        if key in seen:
            rep.error("duplicate package name %r" % name)
        seen[key] = name
        if not source.startswith("./packages/"):
            rep.error("%s: source %r must be ./packages/<dir> (packages live in this repository)" % (name, source))
            continue
        dirname = source[len("./packages/"):].rstrip("/")
        if dirname == pl.TEMPLATE_DIR_NAME:
            rep.error("_template must not be listed in the marketplace")
            continue
        pack = pl.PACKAGES_DIR / dirname
        listed_dirs.add(dirname)
        if not (pack / "apm.yml").is_file():
            rep.error("%s: %s/apm.yml does not exist" % (name, source))
            continue
        m = pl.load_yaml_file(pack / "apm.yml") or {}
        if m.get("name") != name:
            rep.error("%s: entry name differs from %s/apm.yml name %r" % (name, source, m.get("name")))
        if str(m.get("version")) != str(version):
            rep.error("%s: entry version %r differs from package version %r (run `make sync`)" % (name, version, m.get("version")))

    # Unique names across package manifests, including unlisted ones.
    manifest_names: Dict[str, str] = {}
    for pack in pl.package_dirs():
        if pack.name not in listed_dirs:
            rep.error("packages/%s is not listed in the marketplace (run `make sync`)" % pack.name)
        try:
            n = (pl.load_yaml_file(pack / "apm.yml") or {}).get("name")
        except Exception:  # noqa: BLE001 - reported by validate_pack
            continue
        if isinstance(n, str):
            if n.lower() in manifest_names:
                rep.error("package name %r is declared by both packages/%s and packages/%s" % (n, manifest_names[n.lower()], pack.name))
            manifest_names[n.lower()] = pack.name

    gen = pl.REPO_ROOT / pl.MARKETPLACE_JSON_REL
    if not gen.is_file():
        rep.error("%s is missing (run `make pack`)" % pl.MARKETPLACE_JSON_REL.as_posix())
    else:
        try:
            data = json.loads(gen.read_text(encoding="utf-8"))
            gen_names = sorted(p.get("name") for p in data.get("plugins", []))
            if gen_names != sorted(seen.values()):
                rep.error("marketplace.json plugins %s differ from apm.yml entries %s (run `make pack`)" % (gen_names, sorted(seen.values())))
            if data.get("name") != root.get("name"):
                rep.error("marketplace.json name differs from apm.yml name")
        except ValueError as exc:
            rep.error("marketplace.json is not valid JSON: %s" % exc)

    rep.print()
    return 0 if rep.ok else 1


if __name__ == "__main__":
    sys.exit(main())
