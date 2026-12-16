---
name: log-commit
description: Use when committing in this repo, or when a task from .claude/TODO.md is finished.
---

# Commit and log

Commit after each coherent piece of work. In the same commit:

1. Add `.claude/commits/YYYY-MM-DD-<slug>.md`: what changed, why, how it was checked, what is
   left open. Add its line at the top of the list in `.claude/commits/README.md`.
2. Move finished items from `.claude/TODO.md` to `.claude/DONE.md` (most recent first), and add
   any new tasks found.
3. Major revision (new paper, design decision, new board, firmware or tool, changed layout):
   update the root `README.md`. Otherwise put `README: no change` on its own line in the commit
   message, which tells the Stop hook it was considered.

Check `git status` for stray files, especially PDFs. Do not push unless the user asks.
