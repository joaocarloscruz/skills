#!/usr/bin/env python3
"""Check that every skill loads: frontmatter, names, description budget, links, README table."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_DESCRIPTION = 300   # characters; every description sits in every session's context
MAX_WORDS = 700         # per SKILL.md; move case-specific material to references/
FRONTMATTER = re.compile(r"\A---\nname: (?P<name>[a-z0-9-]+)\ndescription: (?P<description>[^\n]+)\n---\n")
LINK = re.compile(r"`((?:references|scripts)/[^`\s]+)`|\]\((?!https?:|#)([^)\s]+)\)")


def check(root: Path) -> list[str]:
    problems = []
    folders = sorted(p for p in (root / "skills").iterdir() if p.is_dir())
    readme = (root / "README.md").read_text(encoding="utf-8")
    for folder in folders:
        skill = folder / "SKILL.md"
        if not skill.is_file():
            problems.append(f"{folder.name}: no SKILL.md")
            continue
        text = skill.read_text(encoding="utf-8")
        match = FRONTMATTER.match(text)
        if not match:
            problems.append(f"{folder.name}: frontmatter must be exactly name, then description, one line each")
            continue
        description = match["description"]
        if match["name"] != folder.name:
            problems.append(f"{folder.name}: name is {match['name']!r}")
        if len(description) > MAX_DESCRIPTION:
            problems.append(f"{folder.name}: description is {len(description)} characters, limit {MAX_DESCRIPTION}")
        if ": " in description or " #" in description:
            problems.append(f"{folder.name}: description holds ': ' or ' #', which YAML misreads")
        if len(text.split()) > MAX_WORDS:
            problems.append(f"{folder.name}: SKILL.md is {len(text.split())} words, limit {MAX_WORDS}")
        linked = set()
        for document in folder.rglob("*.md"):
            for groups in LINK.findall(document.read_text(encoding="utf-8")):
                target = (folder if groups[0] else document.parent) / (groups[0] or groups[1])
                linked.add(target.resolve())
                if not target.is_file():
                    problems.append(f"{document.relative_to(root).as_posix()}: missing {groups[0] or groups[1]}")
        for part in ("references", "scripts"):
            for path in (folder / part).rglob("*"):
                if path.is_file() and path.suffix != ".pyc" and path.resolve() not in linked:
                    problems.append(f"{path.relative_to(root).as_posix()}: nothing links to it")
        if f"(skills/{folder.name}/SKILL.md)" not in readme:
            problems.append(f"{folder.name}: not in the README table")
    return problems


if __name__ == "__main__":
    found = check(ROOT)
    print("\n".join(found) or "All skills load.")
    sys.exit(bool(found))
