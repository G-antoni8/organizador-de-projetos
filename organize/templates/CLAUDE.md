# {{Project name}}

{{What it is, in one or two sentences.}}

## Rules
- {{Only what applies to every task: language, essential commands, what never to do.}}

## How to work here
- **Start:** read `MAP.md` and `docs/next-steps.md`. Then open only the note for the topic.
- **End:** update the topic's note and record in `docs/next-steps.md` what changed, what still needs testing and the next step. New notes go into `MAP.md`.
- Did a decision change? Edit the old line instead of adding another.
- This file is read in every conversation: keep it short and put details in `docs/`.
- Use searches and partial reads before opening large files. Take screenshots only for the final check.
- Do not read `docs/history/` or `docs/backup/` unless asked.
- Deleting or moving files: list them and wait for the OK.

## Automatic cleanup (required)
Edited ANY `.md` note, even one line? BEFORE saying you are done:
1. Run `python ~/.claude/skills/organize/scripts/measure.py .` (read-only, cheap). If it is not available, skip this section.
2. Oversized note, broken link or note missing from the map: fix it right away, with a `.bak` backup in `docs/backup/<date>/`, and mention it in one line. Nothing to fix: do not comment.
3. Deleting or moving files: only list them and wait for the OK.
