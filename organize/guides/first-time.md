# First time: set up the structure

The person's request already authorizes creating the structure and reorganizing the notes with a backup. Do steps 1 to 5 without stopping to ask.

## 1. Get to know the project
- Run the measurement (`guides/measure.md`) and keep the "before" numbers.
- List the main folders. Read `CLAUDE.md`, `README.md` and any loose notes. Do not read the whole codebase, just enough to know what the project is.
- If there are independent subprojects, each one gets its own `CLAUDE.md` and `docs/`; the root keeps the shared rules and a `MAP.md` that points to all of them.

## 2. Split by topic
- Choose topics by what the person would ask for ("work on the login", "record the episode"), not by file type.
- Create a note only when there is content for it. In an empty project, the three files from step 3 are enough.
- Notes that already work stay where they are and just go into the map. So does the project's public documentation.

## 3. Create the files
Use the templates in the `templates/` folder, replacing everything between `{{ }}`:
- `CLAUDE.md`: what the project is and the rules that always apply. If it already exists, keep the person's rules and move the details into notes.
- `MAP.md`: one line per note, saying **when** to open it.
- `docs/next-steps.md`: current state and open items.
- `docs/<topic>.md`: one per topic.

Limits: `CLAUDE.md` up to 3,500 tokens (the smaller the better), `docs/next-steps.md` up to 3,000, notes up to 4,000. One token is about 4 bytes.

## 4. Check
- Compare with the backup: is every old rule, decision and open item somewhere?
- Measure again. Fix broken links and notes missing from the map.

## 5. Report the result
In a few lines: tokens read in every conversation, before and after; notes created; where the backup is. Explain that no commands are needed from now on: use one conversation per topic, and say "that's it for today" when stopping midway.

## 6. Ask for an OK on the rest
Only if there is something to propose, show a single list and wait:
- duplicate, abandoned or misplaced files. Before proposing a move, search the project for the file's name and path: if something uses it, do not propose it;
- huge files Claude should not read (video, exports): suggest `permissions.deny` in `.claude/settings.json`, for example `"Read(/videos/**)"`;
- in a shared repository, whether `docs/backup/` should go in `.gitignore`.
