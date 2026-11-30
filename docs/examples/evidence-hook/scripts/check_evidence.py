#!/usr/bin/env python3
"""Claude Code Stop hook: check the required evidence is committed before the agent finishes.

This is deterministic: the same repository state always gives the same answer.

- It only acts on branches named issue-<n>. Any other branch passes.
- Exit 0: nothing to do, or all evidence is present.
- Exit 2: evidence is missing. Claude Code shows stderr to the agent and sends it back to work.
- If the agent has already been sent back once (stop_hook_active), it warns instead of blocking,
  so the session can never get stuck in a loop.
"""
import json
import os
import re
import subprocess
import sys

REQUIRED_FILES = ["report.md", "ledger.md", "verify.log"]


def git(repo, *args):
    result = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    return result.stdout.strip()


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        event = {}

    repo = event.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or "."
    match = re.fullmatch(r"issue-(\d+)", git(repo, "rev-parse", "--abbrev-ref", "HEAD"))
    if not match:
        return 0

    folder = f".verification/issue-{match.group(1)}/"
    # Read the last commit, not the index: a staged but uncommitted file doesn't count.
    committed = set(git(repo, "ls-tree", "-r", "--name-only", "HEAD", "--", folder).splitlines())
    missing = [folder + name for name in REQUIRED_FILES if folder + name not in committed]
    if not any(path.startswith(folder + "screenshots/") for path in committed):
        missing.append(folder + "screenshots/ (at least one image)")

    if not missing:
        return 0

    message = "Required evidence is missing or not committed:\n"
    message += "\n".join(f"- {path}" for path in missing)
    message += "\nCreate and commit it before finishing. (The person saves transcript.md with /export.)"
    print(message, file=sys.stderr)
    return 0 if event.get("stop_hook_active") else 2


if __name__ == "__main__":
    sys.exit(main())
