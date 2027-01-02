#!/usr/bin/env python3
"""Builds plugin/, the version of these skills that a Claude account can install.

sync.sh runs it after every copy. Never edit plugin/ by hand. What changes from skills/:
- <word> becomes {word} in descriptions, because claude.ai rejects angle brackets there.
- "disable-model-invocation: true" becomes a sentence in the description, because that line hides the
  skill from Claude, and in claude.ai projects Claude is the one that has to start it.
- The paths to the pstack library point inside the plugin, not at the Mac.
The version goes up by itself when something changes.
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent
OUT = REPO / "plugin"
MANIFEST = ".claude-plugin/plugin.json"
LIBRARY = "~/.claude/skill-data/pstack"
IN_PLUGIN = "${CLAUDE_SKILL_DIR}/../../skill-data/pstack"
MANUAL = "disable-model-invocation: true\n"
MAX_DESCRIPTION = 1024  # the limit in claude.ai
JUNK = shutil.ignore_patterns("__pycache__", ".DS_Store", "node_modules", ".env*")


def adapt(text, name):
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0]:
        sys.exit(f"{name}: SKILL.md has no frontmatter")
    lines, inside = [], False
    for line in parts[1].splitlines(keepends=True):
        if not line.startswith((" ", "\t", "\n")):
            inside = line.startswith("description:")
        lines.append(re.sub(r"<([^<>]*)>", r"{\1}", line) if inside else line)
    head = "".join(lines)
    if MANUAL in head:
        head = only_when_named(head.replace(MANUAL, ""), name)
    body = parts[2].replace("Expand `~` to an absolute path", "Write it as an absolute path")
    return f"---\n{head}---\n{body.replace(LIBRARY, IN_PLUGIN)}"


def only_when_named(head, name):
    rule = f"Only when the user types /{name} or asks for the {name} skill by name, never on your own initiative. "
    new, n = re.subn(r"^(description: (?:>-\n +|[\"'])?)", lambda m: m[1] + rule, head, count=1, flags=re.M)
    if n != 1:
        sys.exit(f"{name}: SKILL.md has no description")
    text = re.search(r"^description: (.*(?:\n[ \t].*)*)", new, flags=re.M)[1]
    if len(text) > MAX_DESCRIPTION:
        sys.exit(f"{name}: the description is {len(text)} characters in the plugin, over {MAX_DESCRIPTION}")
    return new


def files(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def main():
    with tempfile.TemporaryDirectory() as t:
        new = Path(t, "plugin")
        shutil.copytree(REPO / "skills", new / "skills", ignore=JUNK)
        shutil.copytree(REPO / "licenses", new / "licenses", ignore=JUNK)
        # The guide's pictures are 2 MB that no skill reads
        pictures = REPO / "skill-data/pstack/docs/guide/images"
        shutil.copytree(REPO / "skill-data", new / "skill-data",
                        ignore=lambda d, names: names if Path(d) == pictures else JUNK(d, names))
        for skill in sorted((new / "skills").iterdir()):
            f = skill / "SKILL.md"
            f.write_text(adapt(f.read_text(encoding="utf-8"), skill.name), encoding="utf-8")
        total = len(list((new / "skills").iterdir()))
        (new / "README.md").write_text(
            f"# OneStack\n\nThe {total} skills of [OneStack](https://github.com/SoyDonOnega/onestack) as a plugin. "
            "`build_plugin.py` generates this folder from `skills/`: do not edit it. "
            "The guide to each skill is in the README of the repository.\n", encoding="utf-8")

        old = files(OUT) if OUT.exists() else {}
        before = old.pop(MANIFEST, None)
        if before and old == files(new):
            return
        major, minor, patch = json.loads(before)["version"].split(".") if before else (1, 0, -1)
        manifest = new / MANIFEST
        manifest.parent.mkdir()
        manifest.write_text(json.dumps({
            "name": "onestack",
            "version": f"{major}.{minor}.{int(patch) + 1}",
            "description": f"The {total} skills One uses with Claude Code.",
            "author": {"name": "One", "url": "https://github.com/SoyDonOnega"},
            "repository": "https://github.com/SoyDonOnega/onestack",
        }, indent=2) + "\n", encoding="utf-8")
        shutil.rmtree(OUT, ignore_errors=True)
        shutil.copytree(new, OUT)


main()
