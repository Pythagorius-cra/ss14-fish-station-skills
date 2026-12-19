#!/usr/bin/env python3
"""Fail if this SS14 skills repo contains unexpected top-level trees or pack-dev skills under skills/."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_ROOTS = {
    ".git",
    ".github",
    ".gitignore",
    "LICENSE",
    "NOTICE.md",
    "README.md",
    "docs",
    "pack-dev",
    "scripts",
    "skills",
}
PACK_DEV_IDS = ("ss14-onboarding", "ss14-skill-changelog", "ss14-skill-evals")


def main() -> int:
    errors: list[str] = []

    for path in ROOT.iterdir():
        name = path.name
        if name in ALLOWED_ROOTS or name == "artifacts" or name.startswith("wt-"):
            continue
        errors.append(f"unexpected top-level path: {name}")

    skills = ROOT / "skills"
    for skill_id in PACK_DEV_IDS:
        if (skills / skill_id).exists():
            errors.append(f"pack-dev skill still under skills/: {skill_id}")
        if not (ROOT / "pack-dev" / skill_id / "SKILL.md").is_file():
            errors.append(f"missing pack-dev/{skill_id}/SKILL.md")

    production = [p for p in skills.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()]
    if len(production) != 81:
        errors.append(f"expected 81 production skills, found {len(production)}")

    ecs = (skills / "ss14-fish-ecs-systems" / "SKILL.md").read_text(encoding="utf-8")
    if ".agents/skills/ss14-fish-ecs-systems" in ecs:
        errors.append("ss14-fish-ecs-systems still points at the renamed path inside the game repo")
    if ".agents/skills/ss14-ecs-systems" not in ecs:
        errors.append("ss14-fish-ecs-systems must cite game-repo .agents/skills/ss14-ecs-systems")

    tests = (skills / "ss14-fish-tests-authoring" / "SKILL.md").read_text(encoding="utf-8")
    for needle in ("#655", "#686", "#694"):
        if needle in tests:
            errors.append(f"ss14-fish-tests-authoring still cites {needle}")

    if errors:
        print("FAIL: pack hygiene")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: pack hygiene (81 production skills; pack-dev separated)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
