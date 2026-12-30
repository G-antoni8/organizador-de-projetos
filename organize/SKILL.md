---
name: organize
description: Organizes and cleans up any project's memory to spend fewer tokens - short CLAUDE.md, MAP.md, and one note per topic in docs/. Use for /organize, when the person types just "organize", or when they ask to organize the project, clean up the notes, reduce token usage or shorten CLAUDE.md, and to open or close a topic in a project already organized by this skill.
argument-hint: "[open <topic> | close | cleanup | measure]"
---
# Organize

Request: $ARGUMENTS

Work in the open folder. The skill folder is `${CLAUDE_SKILL_DIR}` (if that did not become a path, it is the folder of this file). Read **only** the guide for the case there:

| Case | Guide |
|---|---|
| No argument, and `MAP.md` or `docs/next-steps.md` is missing | `guides/first-time.md` |
| No argument, and both exist; or "cleanup" | `guides/cleanup.md` |
| `open <topic>`, or resuming something | `guides/open.md` |
| `close`, "that's it for today", "I'm stopping" | `guides/close.md` |
| `measure`, "what is taking up space?" | `guides/measure.md` |

If the project already has equivalent files under other names, such as `MAPA.md` and `docs/proximos-passos.md`, use those instead of creating new ones.

## Rules for every case

- **Notes only.** Do not change the person's code, settings or work files.
- **Back up first.** Before reorganizing a note, copy it to `docs/backup/<YYYY-MM-DD>/`, keeping its path and adding `.bak` to its name (`docs/x.md` becomes `docs/backup/<date>/docs/x.md.bak`). Never overwrite a backup: if it already exists, use `<date>-2`.
- **Delete or move only with an OK.** Put everything in a single list, with the reason for each item, and wait for the answer. Deleted files go to the system trash; if that is not possible, to `docs/backup/`.
- **Nothing gets lost.** When splitting or shortening, every rule, decision and open item must exist at the destination before it leaves the source.
- **Do not make things up.** If two notes contradict each other, the most recent one wins; if you cannot tell, ask.
- **No secrets.** Do not copy passwords, keys or tokens into the notes. If you find one, say so without repeating the value.
- Reply and write the notes in the person's language, in short, plain words.
