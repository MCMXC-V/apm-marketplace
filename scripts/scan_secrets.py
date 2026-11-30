#!/usr/bin/env python3
"""Detect committed secrets in repository files.

A dependency-free first line of defence. It looks for well-known credential
formats and for credential-looking assignments with high-entropy values. It
is not a substitute for GitHub secret scanning and push protection, which
maintainers should enable on the repository.

Usage:
  python scripts/scan_secrets.py             # tracked + untracked, non-ignored files
  python scripts/scan_secrets.py FILE...     # specific files

A line can be exempted with the marker `secret-scan:allow` and a reason on
the same line. Reviewers must check every use.
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path
from typing import Iterable, List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
import packlib as pl  # noqa: E402

ALLOW_MARKER = "secret-scan:allow"
PATTERNS: List[Tuple[str, "re.Pattern[str]"]] = [
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP |ENCRYPTED )?PRIVATE KEY(?: BLOCK)?-----")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,255}|github_pat_[A-Za-z0-9_]{22,255})\b")),
    ("AWS access key ID", re.compile(r"\b(?:AKIA|ASIA|ABIA|ACCA)[A-Z0-9]{16}\b")),
    ("Slack token", re.compile(r"\bxox[abposr]-[A-Za-z0-9-]{10,}\b")),
    ("Slack webhook", re.compile(r"https://hooks\.slack\.com/services/[A-Za-z0-9/]{20,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("OpenAI-style API key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{32,}\b")),
    ("npm token", re.compile(r"\bnpm_[A-Za-z0-9]{36}\b")),
    ("Azure storage connection string", re.compile(r"AccountKey=[A-Za-z0-9+/=]{40,}")),
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
]
ASSIGNMENT = re.compile(
    r"""(?ix)
    \b(?:api[_-]?key|secret|token|passw(?:or)?d|client[_-]?secret|access[_-]?key|auth)\w*
    \s*[:=]\s*
    ["']?([A-Za-z0-9+/_.=-]{20,})["']?
    """
)
SKIP_SUFFIXES = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".gz", ".woff", ".woff2")


def entropy(s: str) -> float:
    counts = {c: s.count(c) for c in set(s)}
    return -sum((n / len(s)) * math.log2(n / len(s)) for n in counts.values())


def scan_text(text: str) -> List[Tuple[int, str]]:
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if ALLOW_MARKER in line:
            continue
        for label, pattern in PATTERNS:
            if pattern.search(line):
                findings.append((lineno, label))
        for m in ASSIGNMENT.finditer(line):
            value = m.group(1)
            if entropy(value) >= 4.0 and not re.fullmatch(r"[a-z_.-]+", value):
                findings.append((lineno, "high-entropy credential assignment"))
    return findings


def repo_files() -> List[Path]:
    out = pl.git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    return [pl.REPO_ROOT / p for p in out.split("\0") if p]


def scan(paths: Iterable[Path]) -> int:
    total = 0
    scanned = 0
    for path in paths:
        if not path.is_file() or path.suffix.lower() in SKIP_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        scanned += 1
        rel = path.relative_to(pl.REPO_ROOT).as_posix() if pl.REPO_ROOT in path.parents else str(path)
        for lineno, label in scan_text(text):
            total += 1
            print("  SECRET %s:%d: possible %s" % (rel, lineno, label))
    status = "FAIL" if total else "OK"
    print("%s secret scan (%d file(s) scanned, %d finding(s))" % (status, scanned, total))
    return 1 if total else 0


def main(argv: List[str]) -> int:
    paths = [Path(a).resolve() for a in argv] if argv else repo_files()
    return scan(paths)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
