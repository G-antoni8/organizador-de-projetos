# Project organizer for Claude Code

A skill that cleans up and organizes a project's memory, so Claude spends fewer tokens.
It works for any project: code, games, websites, videos, studies, writing.

**The idea:** instead of one giant `CLAUDE.md` read in every conversation, the project gets a short rules file, a map, and one note per topic. Claude checks the map and opens only the note it needs.

## How to use it

Open Claude Code in your project folder and paste:

```text
Install the skill from this repository and run it on my project: https://github.com/G-antoni8/organizador-de-projetos
```

Claude installs it, organizes the project and tells you when it is done. After that, just talk to Claude as usual. It will:

- open only the note for the topic you bring up;
- write down what changed and what comes next when a task ends;
- check the notes it edited and fix broken links, oversized notes and notes missing from the map, with a backup.

These are written instructions, so Claude may occasionally miss one. For a full cleanup at any time, type `/organize`, or just `organize`.

## What your project gets

```text
your-project/
├── CLAUDE.md            short rules, always read
├── MAP.md               index: which note to open for each topic
└── docs/
    ├── next-steps.md    where the work stopped and what is left
    ├── <topic>.md       one note per topic, read only when needed
    ├── history/         old records, which Claude does not read
    └── backup/          a copy of each note before a cleanup changes it
```

## Commands

All optional. Plain language works too ("clean up the notes", "that's it for today").

| Command | What it does |
|---|---|
| `/organize` | Sets everything up the first time. After that, runs a full cleanup. |
| `/organize open <topic>` | Resumes a topic by reading only its note |
| `/organize close` | Records where you stopped before you end the conversation |
| `/organize measure` | Shows what is taking up space, without changing anything |

## Works with Obsidian

The notes are plain Markdown and link to each other with Obsidian's `[[wikilink]]` syntax, so a project organized by `/organize` is already a ready-made Obsidian vault:

- `MAP.md` links to every note, and notes link to related notes, so the graph view shows how your topics connect.
- Backups in `docs/backup/` end in `.bak`, so Obsidian ignores them and they do not clutter the graph.
- Nothing to install: no plugin, no settings. Obsidian is optional and the skill works the same without it.

To try it: run `/organize` in your project, then in Obsidian choose **Open folder as vault** and pick the project folder. Start from `MAP.md`.

## Safety

- It does not change your code, only your notes.
- It copies each note to `docs/backup/` before reorganizing it.
- It never deletes or moves files without showing you the list and getting your OK.

Small projects will not save tokens: the savings come when notes grow. Python is optional: with it, measuring is automatic; without it, Claude checks by hand.

## Instructions for the Claude that received this link

1. Clone this repository into a temporary folder, outside the user's project.
2. Copy the `organize/` folder to `~/.claude/skills/organize/` (on Windows, `%USERPROFILE%\.claude\skills\organize\`). If a skill with that name exists and did not come from here, ask before replacing it.
3. If the user asked you to run it on the project, read `~/.claude/skills/organize/SKILL.md` and follow it in the open folder. No restart is needed.
4. Tell the user that the command is `/organize`, and that if it does not show up, they can run `/reload-skills` or open a new conversation.

## Credits

Created by Gabe ([@G-antoni8](https://github.com/G-antoni8)).
