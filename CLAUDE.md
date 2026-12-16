# rpDoppler

Hardware ultrasound Doppler design to complement the pic0rick (`../pic0rick`,
https://github.com/kelu124/pic0rick). Current phase: learn from published designs, then specify.

## Where things are
- `articles/`: source PDFs, git-ignored. The repo is public: never commit them.
- `docs/papers/`: one analysis per paper, with a comparison table in its `README.md`.
- `docs/LESSONS_LEARNED.md`: formulas and design rationale. Read it before any specification work.
- `docs/TRANSDUCERS.md`: piezos, centre frequency, drive and high-voltage source in each paper.
- `docs/LITERATURE.md`: papers analysed and papers still to obtain.
- `.claude/TODO.md`, `.claude/DONE.md`: open and finished work.
- `.claude/commits/`: one note per commit.
- `.claude/skills/`: `paper-analysis`, `log-commit`.
- `.claude/hooks/repo_checks.py`: reminders, wired in `.claude/settings.json`.

## Rules
- New PDF in `articles/`: run `paper-analysis` by default, including medium, depth, speed,
  transducers, centre frequency, high-voltage source and lessons.
- Any formula or design rationale goes in `docs/LESSONS_LEARNED.md` with its source.
- Separate what a source states from what we infer; recompute key numbers.
- Commit regularly with `log-commit`. Major revisions update the root `README.md`.
- Push only when asked.
- Check pic0rick facts against its repo or datasheets, not memory.
