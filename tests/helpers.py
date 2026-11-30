"""Test helpers: throwaway copies of the repository and subprocess wrappers."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import List, Optional

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = REPO_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

BASH = shutil.which("bash")
APM = shutil.which("apm")
COPY_PATHS = ("apm.yml", ".claude-plugin", "packages", "scripts")


def run(cmd: List[str], cwd: Path, env: Optional[dict] = None) -> subprocess.CompletedProcess:
    full_env = dict(os.environ)
    if env:
        full_env.update(env)
    return subprocess.run(
        cmd, cwd=str(cwd), env=full_env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True, encoding="utf-8", errors="replace",
    )


def git(cwd: Path, *args: str) -> str:
    proc = run(["git", "-c", "user.name=test", "-c", "user.email=test@invalid", *args], cwd)
    if proc.returncode != 0:
        raise AssertionError("git %s failed:\n%s" % (" ".join(args), proc.stdout))
    return proc.stdout


class RepoCopy:
    """A temporary copy of the marketplace (apm.yml, marketplace.json, packages, scripts) as a git repo."""

    def __init__(self, init_git: bool = True) -> None:
        self._tmp = tempfile.mkdtemp(prefix="apm-mkt-test-")
        self.root = Path(self._tmp) / "repo"
        self.root.mkdir()
        for rel in COPY_PATHS:
            src = REPO_ROOT / rel
            if src.is_dir():
                shutil.copytree(str(src), str(self.root / rel), ignore=shutil.ignore_patterns("__pycache__"))
            elif src.is_file():
                shutil.copy2(str(src), str(self.root / rel))
        if init_git:
            git(self.root, "init", "-q", "-b", "main")
            git(self.root, "add", "-A")
            git(self.root, "commit", "-qm", "base", "--no-verify")

    def commit_all(self, message: str = "change") -> None:
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", message, "--no-verify")

    def python(self, script: str, *args: str) -> subprocess.CompletedProcess:
        return run([sys.executable, str(self.root / "scripts" / script), *args], self.root)

    def bash(self, script: str, *args: str) -> subprocess.CompletedProcess:
        return run([BASH or "bash", str(self.root / "scripts" / script), *args], self.root)

    def cleanup(self) -> None:
        shutil.rmtree(self._tmp, ignore_errors=True)
