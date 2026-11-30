#!/usr/bin/env python3
"""Validate one delivery package against the marketplace package contract.

Usage:
  python scripts/validate_pack.py <package-name> [--submission] [--no-apm]
  python scripts/validate_pack.py --all [--no-apm]

--submission  treat remaining TODO(participant) markers as errors (used by CI
              for participant packages in a pull request).
--no-apm      skip the `apm pack --dry-run` manifest check.

Exit codes: 0 valid, 1 invalid, 2 usage or environment error.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path
from typing import Any, Dict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import packlib as pl  # noqa: E402

REQUIRED_FILES = (
    "apm.yml",
    "README.md",
    "CHANGELOG.md",
    "PERMISSIONS.md",
    str(pl.SKILL_REL).replace("\\", "/"),
    "tests/smoke-install.sh",
)
PERMISSIONS_HEADINGS = (
    "Filesystem",
    "Commands executed",
    "Network",
    "Remote and destructive actions",
    "Secrets",
    "Assumptions",
)
TEMPLATE_PLACEHOLDERS = ("__PACK_NAME__", "__PARTICIPANT__", "__OWNER_GITHUB__", "__CREATED_DATE__")
FORBIDDEN_DIRS = ("node_modules", "apm_modules", ".verification", ".git")
FORBIDDEN_SUFFIXES = (".exe", ".dll", ".so", ".dylib", ".jar", ".pyc", ".class", ".bin")
FORBIDDEN_NAMES = (".env", ".npmrc", ".pypirc", "id_rsa", "id_ed25519")
MAX_FILE_BYTES = 1024 * 1024
# Characters APM's audit treats as critical or suspicious in agent instructions.
HIDDEN_CHARS = {
    "‪", "‫", "‬", "‭", "‮",  # bidi embeddings/overrides
    "⁦", "⁧", "⁨", "⁩",            # bidi isolates
    "​", "‌", "‍", "⁠", "﻿",  # zero-width
}
TEXT_SUFFIXES = (".md", ".yml", ".yaml", ".json", ".sh", ".py", ".js", ".ts", ".txt", ".toml", ".ps1")


def _norm_include(path: str) -> str:
    """'./.apm/skills/deliver-item/' -> '.apm/skills/deliver-item'."""
    p = path.strip().replace("\\", "/").rstrip("/")
    while p.startswith("./"):
        p = p[2:]
    return p


def check_manifest(pack: Path, m: Any, rep: pl.Report, template: bool) -> Dict[str, Any]:
    if not isinstance(m, dict):
        rep.error("apm.yml must be a mapping")
        return {}
    for key in m:
        if not isinstance(key, str) or (key not in pl.APM_TOP_LEVEL_KEYS and not key.startswith("x-")):
            rep.error("apm.yml: unknown top-level key %r (not in the APM manifest schema; use an x-<name> key for extensions)" % (key,))

    name = m.get("name")
    if template:
        if name != "__PACK_NAME__":
            rep.error("template apm.yml name must be the __PACK_NAME__ placeholder")
    else:
        if not isinstance(name, str) or not pl.NAME_RE.match(name):
            rep.error("apm.yml: name %r must be lowercase words separated by hyphens" % (name,))
        elif name != pack.name:
            rep.error("apm.yml: name %r must equal the directory name %r" % (name, pack.name))
        elif not name.endswith(pl.PACK_SUFFIX):
            rep.error("apm.yml: name %r must end with %r" % (name, pl.PACK_SUFFIX))

    version = m.get("version")
    if not isinstance(version, str) or not pl.SEMVER_RE.match(version):
        rep.error("apm.yml: version %r must be a quoted or plain semantic version such as 0.1.0" % (version,))

    for field in ("description", "author", "license"):
        if not isinstance(m.get(field), str) or not m.get(field, "").strip():
            rep.error("apm.yml: %s is required" % field)

    if "type" in m and m["type"] not in pl.APM_TYPES:
        rep.error("apm.yml: type %r must be one of %s" % (m["type"], sorted(pl.APM_TYPES)))

    targets = m.get("targets")
    if not isinstance(targets, list) or not targets:
        rep.error("apm.yml: targets must list the supported harnesses (include claude)")
    else:
        unknown = [t for t in targets if t not in pl.APM_TARGETS]
        if unknown:
            rep.error("apm.yml: unknown targets %s" % unknown)
        if "claude" not in targets:
            rep.error("apm.yml: targets must include claude (the exercise harness)")
    if "target" in m:
        rep.error("apm.yml: singular 'target' is deprecated in APM; use 'targets'")

    includes = m.get("includes")
    if includes != "auto":
        if not isinstance(includes, list) or not includes:
            rep.error("apm.yml: includes must be 'auto' or a list of published paths")
        else:
            normed = [_norm_include(str(i)) for i in includes]
            if ".apm/skills/deliver-item" not in normed and ".apm/skills" not in normed and ".apm" not in normed:
                rep.error("apm.yml: includes must publish .apm/skills/deliver-item/")
            for inc in includes:
                if ".." in Path(str(inc)).parts or Path(str(inc)).is_absolute():
                    rep.error("apm.yml: include %r escapes the package directory" % (inc,))
                elif not (pack / str(inc)).exists():
                    rep.error("apm.yml: include %r does not exist" % (inc,))

    deps = m.get("dependencies") or {}
    if isinstance(deps, dict):
        for dep in deps.get("apm") or []:
            ref = dep.get("ref") if isinstance(dep, dict) else None
            text = dep if isinstance(dep, str) else (dep.get("git") or dep.get("path") or "") if isinstance(dep, dict) else ""
            local = isinstance(text, str) and text.startswith(("./", "../", "/", "~/"))
            if local:
                rep.error("apm.yml: local-path dependency %r is not reproducible for consumers" % (text,))
            elif not ref and "#" not in str(text):
                rep.error("apm.yml: dependency %r must be pinned to a tag or commit (#ref)" % (dep,))
        if deps.get("mcp"):
            rep.warn("apm.yml declares MCP servers; declare them in PERMISSIONS.md (consumers must approve executables)")

    ext = m.get("x-delivery-pack")
    if not isinstance(ext, dict):
        rep.error("apm.yml: x-delivery-pack block is required (contract, owner.name, owner.github)")
        return m
    if ext.get("contract") != 1:
        rep.error("apm.yml: x-delivery-pack.contract must be 1")
    owner = ext.get("owner")
    if not isinstance(owner, dict):
        rep.error("apm.yml: x-delivery-pack.owner is required")
    else:
        if not isinstance(owner.get("name"), str) or not owner["name"].strip():
            rep.error("apm.yml: x-delivery-pack.owner.name is required")
        gh = owner.get("github")
        if not template and (not isinstance(gh, str) or not pl.GITHUB_HANDLE_RE.match(gh)):
            rep.error("apm.yml: x-delivery-pack.owner.github %r must be a GitHub handle without @" % (gh,))
    return m


def check_skill(pack: Path, rep: pl.Report) -> None:
    skills_root = pack / ".apm" / "skills"
    skill = pack / pl.SKILL_REL
    if not skill.is_file():
        return
    try:
        fm, body = pl.parse_frontmatter(skill.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        rep.error("deliver-item SKILL.md frontmatter is not valid YAML: %s" % exc)
        return
    if fm is None:
        rep.error("deliver-item SKILL.md must start with YAML frontmatter")
        return
    if fm.get("name") != "deliver-item":
        rep.error("deliver-item SKILL.md frontmatter name must be 'deliver-item' (got %r)" % (fm.get("name"),))
    if not isinstance(fm.get("description"), str) or len(fm["description"].strip()) < 20:
        rep.error("deliver-item SKILL.md needs a description that says when to use it")
    if not body.strip():
        rep.error("deliver-item SKILL.md has no body")
    for other in sorted(p for p in skills_root.iterdir() if p.is_dir()) if skills_root.is_dir() else []:
        sk = other / "SKILL.md"
        if not sk.is_file():
            rep.error(".apm/skills/%s has no SKILL.md" % other.name)
            continue
        try:
            ofm, _ = pl.parse_frontmatter(sk.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            rep.error(".apm/skills/%s/SKILL.md frontmatter is not valid YAML: %s" % (other.name, exc))
            continue
        if not ofm or ofm.get("name") != other.name:
            rep.error(".apm/skills/%s/SKILL.md frontmatter name must equal the folder name" % other.name)


def check_docs(pack: Path, version: Any, rep: pl.Report) -> None:
    changelog = pack / "CHANGELOG.md"
    if changelog.is_file() and isinstance(version, str):
        if ("## [%s]" % version) not in changelog.read_text(encoding="utf-8"):
            rep.error("CHANGELOG.md has no '## [%s]' entry for the apm.yml version" % version)
    perms = pack / "PERMISSIONS.md"
    if perms.is_file():
        text = perms.read_text(encoding="utf-8")
        for h in PERMISSIONS_HEADINGS:
            if ("## %s" % h) not in text:
                rep.error("PERMISSIONS.md is missing the '## %s' section" % h)
    readme = pack / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8").lower()
        if "## installation" not in text:
            rep.error("README.md is missing an '## Installation' section")
        if "owner" not in text:
            rep.error("README.md must name the package owner")
    tests = pack / "tests"
    others = [p for p in tests.rglob("*") if p.is_file() and p.name not in ("smoke-install.sh", "README.md")] if tests.is_dir() else []
    if not others:
        rep.error("tests/ must contain at least one test or fixture besides smoke-install.sh")


def check_hygiene(pack: Path, rep: pl.Report, template: bool, submission: bool) -> None:
    todo_count = 0
    for path in sorted(pack.rglob("*")):
        rel = path.relative_to(pack).as_posix()
        if path.is_symlink():
            rep.error("%s is a symlink (not allowed in packages)" % rel)
            continue
        parts = path.relative_to(pack).parts
        if any(part in FORBIDDEN_DIRS for part in parts):
            rep.error("%s is inside a forbidden directory (%s)" % (rel, ", ".join(FORBIDDEN_DIRS)))
            continue
        if path.is_dir():
            if path.name == "bin" and path.parent == pack:
                rep.warn("bin/ executables are gated by APM trust prompts; declare them in PERMISSIONS.md")
            continue
        if path.name in FORBIDDEN_NAMES or path.name.startswith(".env"):
            rep.error("%s looks like a credentials file" % rel)
        if path.suffix.lower() in FORBIDDEN_SUFFIXES:
            rep.error("%s is a compiled binary; packages must be reviewable source" % rel)
        if path.stat().st_size > MAX_FILE_BYTES:
            rep.error("%s is larger than 1 MiB" % rel)
        if path.suffix.lower() in TEXT_SUFFIXES or path.name in ("CODEOWNERS",):
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                rep.error("%s is not valid UTF-8" % rel)
                continue
            bad = sorted({"U+%04X" % ord(c) for c in text if c in HIDDEN_CHARS or 0xE0000 <= ord(c) <= 0xE007F})
            if bad:
                rep.error("%s contains hidden Unicode characters %s" % (rel, ", ".join(bad)))
            todo_count += text.count(pl.TODO_MARKER)
            if not template:
                for ph in TEMPLATE_PLACEHOLDERS:
                    if ph in text:
                        rep.error("%s still contains the template placeholder %s" % (rel, ph))
            if path.suffix == ".sh" and not text.startswith("#!"):
                rep.error("%s must start with a shebang line" % rel)
    if todo_count and not template:
        msg = "%d %s marker(s) remain; replace them before submitting" % (todo_count, pl.TODO_MARKER)
        if submission:
            rep.error(msg)
        else:
            rep.warn(msg)


def check_apm(pack: Path, rep: pl.Report) -> None:
    apm = shutil.which("apm")
    if not apm:
        rep.error("apm CLI not found on PATH (use --no-apm to skip this check)")
        return
    proc = pl.run([apm, "pack", "--dry-run"], cwd=pack)
    if proc.returncode != 0:
        tail = "\n".join(proc.stdout.strip().splitlines()[-5:])
        rep.error("`apm pack --dry-run` failed in the package directory:\n%s" % tail)


def validate(pack: Path, submission: bool = False, use_apm: bool = True) -> pl.Report:
    template = pack.name == pl.TEMPLATE_DIR_NAME
    rep = pl.Report("packages/%s" % pack.name)
    if not pack.is_dir():
        rep.error("package directory does not exist")
        return rep
    for rel in REQUIRED_FILES:
        if not (pack / rel).is_file():
            rep.error("missing required file %s" % rel)
    manifest: Dict[str, Any] = {}
    if (pack / "apm.yml").is_file():
        try:
            manifest = check_manifest(pack, pl.load_yaml_file(pack / "apm.yml"), rep, template)
        except Exception as exc:  # noqa: BLE001
            rep.error("apm.yml is not valid YAML: %s" % exc)
    check_skill(pack, rep)
    check_docs(pack, manifest.get("version"), rep)
    check_hygiene(pack, rep, template, submission)
    if use_apm and not template and rep.ok:
        check_apm(pack, rep)
    return rep


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("package", nargs="?", help="directory name under packages/")
    ap.add_argument("--all", action="store_true", help="validate every package, including _template")
    ap.add_argument("--submission", action="store_true")
    ap.add_argument("--no-apm", action="store_true")
    args = ap.parse_args(argv)
    if args.all == bool(args.package):
        ap.error("give exactly one of <package> or --all")
    if args.package and ("/" in args.package or "\\" in args.package or args.package in (".", "..")):
        ap.error("package must be a directory name under packages/")
    packs = pl.package_dirs(include_template=True) if args.all else [pl.PACKAGES_DIR / args.package]
    ok = True
    for pack in packs:
        rep = validate(pack, submission=args.submission, use_apm=not args.no_apm)
        rep.print()
        ok = ok and rep.ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
