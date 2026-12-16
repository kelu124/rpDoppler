# Set up repo tracking, skills and hooks

**What:** CLAUDE.md, `paper-analysis` and `log-commit` skills, TODO/DONE, commit log, hooks, and a
`.gitignore` that keeps article PDFs out of this public repo.

**Hooks** (`.claude/hooks/repo_checks.py`):
- Session start and each prompt: lists PDFs without an analysis, so they get one by default.
- Stop: asks once if a paper is missing from the lessons file, the last commit has no note, or
  major paths changed since README.md was last committed. A script cannot judge "major", so it
  flags and Claude decides; `README: no change` in a commit message records a "no".

**Checked:** hook script run against a throwaway repo for each case.
