"""Measures a project's notes (.md). Read-only, never changes anything.

Usage: python measure.py [project folder]
"""
import hashlib
import os
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

IGNORE = {
    "node_modules", "venv", "env", "__pycache__", "dist", "build", "target",
    "vendor", "Library", "site-packages",
}
CLAUDE_LIMIT = 3500
STEPS_LIMIT = 3000
NOTE_LIMIT = 4000
LARGE_MB = 20
MAX_LINES = 25
# The Portuguese names come from the first version of this skill.
MAP_NAMES = ("MAP.md", "MAPA.md")
STEPS_NAMES = ("next-steps.md", "proximos-passos.md")
HISTORY_NAMES = {"history", "historico"}


def list_files(root):
    for folder, subfolders, names in os.walk(root):
        rel = Path(folder).relative_to(root)
        subfolders[:] = [
            s for s in subfolders
            if s not in IGNORE and not s.startswith(".")
            and not (rel.name == "docs" and s == "backup")
        ]
        for name in names:
            yield Path(folder) / name


def limit_for(path):
    if path.name == "CLAUDE.md":
        return CLAUDE_LIMIT
    if path.name in STEPS_NAMES:
        return STEPS_LIMIT
    return NOTE_LIMIT


def extract_links(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    for target in re.findall(r"\[\[([^\]\n]+)\]\]", text):
        target = re.split(r"\\?\||#", target)[0].strip()
        if target:
            yield "wiki", target
    pattern = r"\]\((?:<([^>\n]+)>|([^)\s]+))(?:\s+[\"'][^)\n]*)?\)"
    for bracketed, plain in re.findall(pattern, text):
        target = unquote((bracketed or plain).split("#")[0])
        if target and not re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", target):
            yield "md", target


def resolve_link(kind, target, source, root, by_name):
    """Return the file the link points to, or None if it does not exist."""
    if kind == "md":
        bases = [root / target.lstrip("/")] if target.startswith("/") else [source.parent / target]
    else:
        bases = [root / target, source.parent / target]
    for base in bases:
        options = [base]
        if kind == "wiki":
            options.insert(0, base.with_name(base.name + ".md"))
        for option in options:
            if option.exists():
                return option.resolve()
    if kind == "wiki":
        suffix = target.replace("\\", "/").lower()
        for name in (suffix + ".md", suffix):
            for path in by_name.get(name.split("/")[-1], []):
                if ("/" + path.as_posix().lower()).endswith("/" + name):
                    return path.resolve()
    return None


def show(title, lines):
    print(f"\n{title}: {len(lines) or 'none'}")
    for line in lines[:MAX_LINES]:
        print("  " + line)
    if len(lines) > MAX_LINES:
        print(f"  ... and {len(lines) - MAX_LINES} more")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not root.is_dir():
        sys.exit(f"Folder not found: {root}")

    files = sorted(list_files(root))
    notes = [a for a in files if a.suffix.lower() == ".md"]
    by_name = defaultdict(list)
    for a in files:
        by_name[a.name.lower()].append(a)

    def rel(path):
        return path.relative_to(root).as_posix()

    def is_history(path):
        return bool(HISTORY_NAMES & set(path.relative_to(root).parts))

    tokens, oversized, broken = {}, [], []
    same = defaultdict(list)
    links = defaultdict(set)
    for note in notes:
        data = note.read_bytes()
        tokens[note] = len(data) // 4
        if data.strip():
            same[hashlib.sha256(data).hexdigest()].append(note)
        if is_history(note):
            continue
        if tokens[note] > limit_for(note):
            oversized.append(note)
        for kind, target in extract_links(data.decode("utf-8", "replace")):
            dest = resolve_link(kind, target, note, root, by_name)
            if dest:
                links[note.resolve()].add(dest)
            else:
                broken.append(f"{rel(note)} -> {target}")

    print(f"Project: {root}")
    print(f"Notes: {len(notes)}, about {sum(tokens.values())} tokens in total")

    main_file = root / "CLAUDE.md"
    if main_file in tokens:
        print(f"Read in every conversation (root CLAUDE.md): about {tokens[main_file]} tokens")
    else:
        print("No CLAUDE.md in the root")
    map_file = next((root / n for n in MAP_NAMES if root / n in tokens), root / MAP_NAMES[0])
    docs = root / "docs"
    steps_file = next((docs / n for n in STEPS_NAMES if docs / n in tokens), docs / STEPS_NAMES[0])
    start = [map_file, steps_file]
    for path in start:
        if path in tokens:
            print(f"Read at the start of a task ({rel(path)}): about {tokens[path]} tokens")
        else:
            print(f"Missing {rel(path)}")

    oversized.sort(key=lambda n: -tokens[n])
    show("Over the limit", [f"{rel(n)}: {tokens[n]} (limit {limit_for(n)})" for n in oversized])
    show("Broken links", sorted(set(broken)))

    if map_file in tokens:
        # Subproject maps count when the main map leads to them.
        mapped, queue = set(), [map_file.resolve()]
        while queue:
            current = queue.pop()
            for dest in links[current]:
                if dest not in mapped:
                    mapped.add(dest)
                    if dest.name in MAP_NAMES:
                        queue.append(dest)
        exempt = {"CLAUDE.md", "README.md", *MAP_NAMES}
        unmapped = [n for n in notes
                    if n.name not in exempt and not is_history(n) and n.resolve() not in mapped]
        show("Missing from the map", [rel(n) for n in unmapped])

    show("Repeated notes", [" = ".join(map(rel, g)) for g in same.values() if len(g) > 1])

    heavy = [(a.stat().st_size / 1048576, a) for a in files if a.is_file()]
    heavy = sorted((p for p in heavy if p[0] > LARGE_MB), key=lambda p: -p[0])
    show(f"Files over {LARGE_MB} MB", [f"{rel(a)}: {mb:.0f} MB" for mb, a in heavy])


if __name__ == "__main__":
    main()
