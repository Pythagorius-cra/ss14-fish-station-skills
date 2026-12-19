#!/usr/bin/env python3
"""Write fish-station skill bridge SKILL.md files from AUTHORING_POLICY.md.

check-skill-bridges.ps1 only verifies bridges. It does not create them.
This script writes the four compatibility SKILL.md files for skills that
already exist under <game-repo>/.agents/skills/<name>/.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
NAME_RE = re.compile(r"^name:\s*(.+?)\s*$", re.MULTILINE)
DESC_RE = re.compile(r"^description:\s*(.+?)\s*$", re.MULTILINE)

BRIDGES = (
    (".agent/skills", "Antigravity Bridge", True),
    (".claude/skills", "Claude Bridge", False),
    (".cursor/skills", "Cursor Bridge", False),
    (".github/skills", "GitHub Copilot Bridge", True),
)


def parse_frontmatter(skill_md: Path) -> tuple[str, str]:
    text = skill_md.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise SystemExit(f"no YAML frontmatter in {skill_md}")
    frontmatter = match.group(1)
    name = NAME_RE.search(frontmatter)
    description = DESC_RE.search(frontmatter)
    if not name or not description:
        raise SystemExit(f"frontmatter missing name/description in {skill_md}")
    # Keep the raw YAML values, including quotes. check-skill-bridges.ps1
    # compares description strings exactly, so stripping quotes would fail.
    return name.group(1).strip(), description.group(1).strip()


def render_bridge(skill_id: str, description: str, title: str, with_source: bool) -> str:
    source = f"../../../.agents/skills/{skill_id}/SKILL.md"
    lines = [
        "---",
        f"name: {skill_id}",
        f"description: {description}",
    ]
    if with_source:
        lines.extend(
            [
                "metadata:",
                f'  source_skill: "{source}"',
            ]
        )
    lines.extend(
        [
            "---",
            "",
            f"# {title}",
            "",
            "Canonical source skill file:",
            f"{source}.",
            "",
            "Use that file as the entrypoint and load resources from the same source skill directory.",
            "",
        ]
    )
    return "\n".join(lines)


def write_bridges(game_repo: Path, skill_ids: list[str], dry_run: bool) -> int:
    source_root = game_repo / ".agents" / "skills"
    if not source_root.is_dir():
        print(f"missing {source_root}", file=sys.stderr)
        return 1

    errors = 0
    for skill_id in skill_ids:
        skill_md = source_root / skill_id / "SKILL.md"
        if not skill_md.is_file():
            print(f"missing source skill: {skill_md}", file=sys.stderr)
            errors += 1
            continue
        name, description = parse_frontmatter(skill_md)
        name_value = name.strip('"')
        if name_value != skill_id:
            print(f"{skill_id}: frontmatter name is {name!r}", file=sys.stderr)
            errors += 1
            continue
        for rel, title, with_source in BRIDGES:
            dest = game_repo / rel / skill_id / "SKILL.md"
            body = render_bridge(skill_id, description, title, with_source)
            print(f"{'would write' if dry_run else 'write'} {dest}")
            if dry_run:
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(body, encoding="utf-8")
    return 1 if errors else 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--game-repo", type=Path, required=True, help="Path to a fish-station clone")
    p.add_argument(
        "--skill",
        action="append",
        dest="skills",
        default=[],
        help="Skill folder name under .agents/skills (repeatable)",
    )
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    if not args.skills:
        print("pass at least one --skill", file=sys.stderr)
        return 2
    return write_bridges(args.game_repo.resolve(), args.skills, args.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
