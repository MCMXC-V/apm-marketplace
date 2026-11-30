#!/usr/bin/env python3
"""Regenerate LEADERBOARD.md from the grade files in grades/.

Each grades/<pack>-v<version>.md starts with simple front matter
(key: value lines between --- markers). The leaderboard shows each pack's
most recently graded version, highest score first.

    python .claude/skills/grade-pack/leaderboard.py          write LEADERBOARD.md
    python .claude/skills/grade-pack/leaderboard.py --check  fail if it is out of date
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GRADES = ROOT / "grades"
OUTPUT = ROOT / "LEADERBOARD.md"
REQUIRED = ["pack", "version", "score", "rank", "honesty", "badges", "graded", "delivered"]


def read_front_matter(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{path.name}: missing front matter")
    fields = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    missing = [key for key in REQUIRED if not fields.get(key)]
    if missing:
        raise ValueError(f"{path.name}: missing {', '.join(missing)}")
    fields["score"] = int(fields["score"])
    fields["file"] = path.name
    return fields


def version_key(version):
    return tuple(int(part) if part.isdigit() else 0 for part in version.split("."))


def build():
    latest = {}
    for path in sorted(GRADES.glob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        grade = read_front_matter(path)
        key = (grade["graded"], version_key(grade["version"]))
        current = latest.get(grade["pack"])
        if current is None or key > (current["graded"], version_key(current["version"])):
            latest[grade["pack"]] = grade

    rows = sorted(latest.values(), key=lambda g: (-g["score"], g["pack"]))
    out = [
        "# Leaderboard",
        "",
        "Each pack's most recently graded version. Grades come from `/grade-pack` and are merged by pull request.",
        "See [how grading works](grades/README.md).",
        "",
    ]
    if not rows:
        out.append("No packs graded yet.")
    else:
        out += [
            "| # | Pack | Version | Score | Rank | Badges | Honesty | Graded |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for place, g in enumerate(rows, start=1):
            badges = "" if g["badges"].lower() == "none" else g["badges"]
            honesty = "✅" if g["honesty"].lower() == "pass" else "❌"
            out.append(
                f"| {place} | [{g['pack']}](grades/{g['file']}) | {g['version']} | {g['score']} | "
                f"{g['rank']} | {badges} | {honesty} | {g['graded']} |"
            )
    return "\n".join(out) + "\n"


def main(argv):
    content = build()
    if "--check" in argv:
        current = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
        if current != content:
            print("LEADERBOARD.md is out of date. Run: python .claude/skills/grade-pack/leaderboard.py")
            return 1
        print("LEADERBOARD.md is up to date.")
        return 0
    OUTPUT.write_text(content, encoding="utf-8", newline="\n")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
