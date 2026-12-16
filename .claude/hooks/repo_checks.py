#!/usr/bin/env python3
"""Repo housekeeping hooks (wired in .claude/settings.json).

articles  SessionStart / UserPromptSubmit: list PDFs in articles/ that have no
          note in docs/papers/, so Claude analyses them by default.
stop      Stop: ask Claude to continue once if
          - a paper note is not cited in docs/LESSONS_LEARNED.md
          - a paper note has no "## Transducer" section, no centre frequency or
            high-voltage source row, or is not in docs/TRANSDUCERS.md
          - the last commit has no note in .claude/commits/
          - major paths changed since README.md was last committed
            (a commit with a "README: no change" line is exempt)
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
PAPERS = ROOT / "docs/papers"
LESSONS = ROOT / "docs/LESSONS_LEARNED.md"
TRANSDUCERS = ROOT / "docs/TRANSDUCERS.md"
MAJOR = ("CLAUDE.md", "docs/", "hardware/", "firmware/", "software/", "python/",
         ".claude/skills/", ".claude/hooks/")


def git(*args):
    out = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    return out.stdout.strip() if out.returncode == 0 else ""


def notes():
    return [p for p in sorted(PAPERS.glob("*.md")) if p.name != "README.md"]


def unanalysed():
    done = set()
    for note in notes():
        done.update(m.strip() for m in
                    re.findall(r"^source_pdf:(.*)$", note.read_text(), re.M))
    pdfs = sorted(p.name for p in (ROOT / "articles").glob("*")
                  if p.suffix.lower() == ".pdf")
    return [p for p in pdfs if p not in done]


def changed(commit):
    return git("show", "--format=", "--name-only", "-m", "--first-parent", commit).splitlines()


def stop_problems():
    problems = []
    lessons = LESSONS.read_text() if LESSONS.exists() else ""
    transducers = TRANSDUCERS.read_text() if TRANSDUCERS.exists() else ""
    for note in notes():
        if not re.search(r"^## Transducer", note.read_text(), re.M):
            problems.append(f"docs/papers/{note.name} has no '## Transducer' section: add it, "
                            "or state there why it is not relevant.")
        for row in ("Centre frequency", "High-voltage source"):
            if not re.search(rf"^\| *{row}", note.read_text(), re.M):
                problems.append(f"docs/papers/{note.name} has no '| {row} |' row: add it, "
                                "with 'Not stated' if the paper is silent.")
        if note.name not in transducers:
            problems.append(f"docs/papers/{note.name} is not listed in docs/TRANSDUCERS.md: "
                            "log its piezos/transducers, or list it as having none.")
        if note.name not in lessons:
            problems.append(f"docs/papers/{note.name} is not cited in "
                            "docs/LESSONS_LEARNED.md: log its formulas and rationale there.")
    if git("rev-parse", "HEAD") and not any(
            f.startswith(".claude/commits/") for f in changed("HEAD")):
        problems.append("The last commit has no note in .claude/commits/: add one "
                        "(log-commit skill).")
    last_readme = git("log", "-1", "--format=%H", "--", "README.md")
    stale = []
    for commit in git("rev-list", f"{last_readme}..HEAD").split() if last_readme else []:
        if re.search(r"^README: no change", git("show", "-s", "--format=%B", commit), re.M | re.I):
            continue
        if any(f.startswith(MAJOR) for f in changed(commit)):
            stale.append(git("show", "-s", "--format=%h %s", commit))
    if stale:
        problems.append("README.md may be out of date after: " + "; ".join(stale) +
                        ". Update it if any of these is a major revision.")
    return problems


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "articles":
        todo = unanalysed()
        if todo:
            print("New article(s) without an analysis: " + ", ".join(todo) +
                  ". By default, run the paper-analysis skill on them (including "
                  "docs/LESSONS_LEARNED.md, and the piezos/transducers, centre "
                  "frequency and high-voltage source in "
                  "docs/TRANSDUCERS.md), unless the user has asked otherwise.")
    elif mode == "stop":
        try:
            event = json.load(sys.stdin)
        except ValueError:
            event = {}
        if event.get("stop_hook_active"):
            return  # already asked once this turn; never loop
        problems = stop_problems()
        if problems:
            print(json.dumps({"decision": "block", "reason": "\n".join(problems)}))
    else:
        sys.exit("usage: repo_checks.py articles|stop")


if __name__ == "__main__":
    main()
