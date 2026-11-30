"""Shared helpers for the marketplace validation scripts.

Standard library plus PyYAML only, compatible with Python 3.8+.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    import yaml
except ImportError:  # pragma: no cover - environment problem, not a code path
    sys.stderr.write("ERROR: PyYAML is required (pip install -r requirements-dev.txt)\n")
    sys.exit(2)

REPO_ROOT = Path(__file__).resolve().parent.parent
PACKAGES_DIR = REPO_ROOT / "packages"
TEMPLATE_DIR_NAME = "_template"
EXAMPLE_PACK = "example-delivery-pack"
PACK_SUFFIX = "-delivery-pack"
SKILL_REL = Path(".apm") / "skills" / "deliver-item" / "SKILL.md"
MARKETPLACE_JSON_REL = Path(".claude-plugin") / "marketplace.json"

# Names: lowercase letters and digits in hyphen-separated words.
NAME_RE = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)
GITHUB_HANDLE_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")
RESULT_STATES = ("PASS", "FAIL", "PARTIAL", "BLOCKED", "ERROR", "HUMAN_REVIEW_REQUIRED")
TODO_MARKER = "TODO(participant)"

# Top-level apm.yml keys documented in the APM manifest schema
# (https://microsoft.github.io/apm/reference/manifest-schema/). x-<name>
# vendor keys are also allowed.
APM_TOP_LEVEL_KEYS = frozenset(
    {
        "$schema", "name", "version", "description", "author", "license",
        "targets", "type", "scripts", "includes", "registries", "default_host",
        "dependencies", "devDependencies", "compilation", "policy",
        "marketplace", "replace", "marketplaces", "executables", "lifecycle",
    }
)
APM_TYPES = frozenset({"instructions", "skill", "hybrid", "prompts"})
APM_TARGETS = frozenset(
    {
        "copilot", "claude", "grok-build", "cursor", "opencode", "codex",
        "gemini", "antigravity", "windsurf", "kiro", "hermes", "grok-bot",
        "agent-skills",
    }
)


class DuplicateKeyError(yaml.YAMLError):
    pass


class _StrictLoader(yaml.SafeLoader):
    """SafeLoader that rejects duplicate mapping keys."""


def _construct_mapping(loader: _StrictLoader, node: yaml.MappingNode, deep: bool = False) -> Dict[Any, Any]:
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in seen:
            raise DuplicateKeyError(
                "duplicate key %r at line %d" % (key, key_node.start_mark.line + 1)
            )
        seen.add(key)
    return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)


_StrictLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


def load_yaml_text(text: str) -> Any:
    return yaml.load(text, Loader=_StrictLoader)  # noqa: S506 - strict SafeLoader subclass


def load_yaml_file(path: Path) -> Any:
    return load_yaml_text(path.read_text(encoding="utf-8"))


def parse_frontmatter(text: str) -> Tuple[Optional[Dict[str, Any]], str]:
    """Return (frontmatter dict or None, body)."""
    if not text.startswith("---"):
        return None, text
    lines = text.splitlines(keepends=True)
    if lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            data = load_yaml_text("".join(lines[1:i])) or {}
            if not isinstance(data, dict):
                return None, text
            return data, "".join(lines[i + 1:])
    return None, text


def package_dirs(include_template: bool = False) -> List[Path]:
    if not PACKAGES_DIR.is_dir():
        return []
    out = []
    for p in sorted(PACKAGES_DIR.iterdir()):
        if not p.is_dir():
            continue
        if p.name == TEMPLATE_DIR_NAME and not include_template:
            continue
        out.append(p)
    return out


def run(cmd: List[str], cwd: Optional[Path] = None, check: bool = False, env: Optional[Dict[str, str]] = None) -> subprocess.CompletedProcess:
    full_env = None
    if env:
        full_env = dict(os.environ)
        full_env.update(env)
    return subprocess.run(
        cmd, cwd=str(cwd) if cwd else None, check=check, env=full_env,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True,
        encoding="utf-8", errors="replace",
    )


def git(*args: str, cwd: Optional[Path] = None) -> str:
    proc = run(["git", *args], cwd=cwd or REPO_ROOT)
    if proc.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), proc.stdout.strip()))
    return proc.stdout


class Report:
    """Collects errors and warnings and prints them consistently."""

    def __init__(self, scope: str) -> None:
        self.scope = scope
        self.errors: List[str] = []
        self.warnings: List[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def print(self) -> None:
        for w in self.warnings:
            print("  WARN  %s: %s" % (self.scope, w))
        for e in self.errors:
            print("  ERROR %s: %s" % (self.scope, e))
        status = "FAIL" if self.errors else "OK"
        print("%s %s (%d error(s), %d warning(s))" % (status, self.scope, len(self.errors), len(self.warnings)))

    @property
    def ok(self) -> bool:
        return not self.errors
