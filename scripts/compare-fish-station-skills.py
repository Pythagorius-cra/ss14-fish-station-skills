#!/usr/bin/env python3
"""Compare this pack's skills/ against fish-station's .agents/skills.

Does **not** clone or hit the network by default (safe for CI). Point it at a
local checkout or a previously cloned tree.

Prints three sets:
  only-in-pack   — dirs in this repo's skills/ missing from fish-station
  only-in-game   — dirs in fish-station missing from this pack
  both           — dirs present in both

Examples
--------
Local game checkout::

  python3 scripts/compare-fish-station-skills.py \\
    --game-skills /path/to/fish-station/.agents/skills

Relative to a sibling clone::

  python3 scripts/compare-fish-station-skills.py \\
    --game-repo ../fish-station

Optional manual shallow clone (NOT for CI; requires network)::

  git clone --depth 1 --filter=blob:none --sparse \\
    https://github.com/makura-games/fish-station.git /tmp/fish-station
  cd /tmp/fish-station && git sparse-checkout set .agents/skills
  python3 /path/to/ss14-fish-station-skills/scripts/compare-fish-station-skills.py \\
    --game-skills /tmp/fish-station/.agents/skills

CI: skip this script, or run it only when a workspace already has fish-station
checked out via a path input / optional artifact — never ``git clone`` in the
default skills-lint workflow.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Compare pack skills/ vs fish-station .agents/skills (offline)."
    )
    p.add_argument(
        "--pack-skills",
        type=Path,
        default=None,
        help="This pack's skills/ directory (default: <repo>/skills)",
    )
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument(
        "--game-skills",
        type=Path,
        help="Path to fish-station .agents/skills",
    )
    src.add_argument(
        "--game-repo",
        type=Path,
        help="Path to fish-station repo root (uses <repo>/.agents/skills)",
    )
    p.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON instead of text",
    )
    return p.parse_args()


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def list_skill_ids(skills_dir: Path) -> set[str]:
    if not skills_dir.is_dir():
        raise FileNotFoundError(f"not a directory: {skills_dir}")
    return {p.name for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith(".")}


def main() -> int:
    args = parse_args()
    pack_skills = args.pack_skills or (repo_root() / "skills")
    if args.game_skills is not None:
        game_skills = args.game_skills
    else:
        game_skills = args.game_repo / ".agents" / "skills"

    try:
        pack = list_skill_ids(pack_skills)
        game = list_skill_ids(game_skills)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        print(
            "Hint: pass --game-skills or --game-repo pointing at a local fish-station tree. "
            "This script does not clone. See docs/PACK-MAINTENANCE.md.",
            file=sys.stderr,
        )
        return 2

    only_pack = sorted(pack - game)
    only_game = sorted(game - pack)
    both = sorted(pack & game)

    if args.json:
        import json

        print(
            json.dumps(
                {
                    "pack_skills": str(pack_skills.resolve()),
                    "game_skills": str(game_skills.resolve()),
                    "only_in_pack": only_pack,
                    "only_in_game": only_game,
                    "both": both,
                    "counts": {
                        "pack": len(pack),
                        "game": len(game),
                        "only_in_pack": len(only_pack),
                        "only_in_game": len(only_game),
                        "both": len(both),
                    },
                },
                indent=2,
            )
        )
        return 0

    print(f"pack:  {pack_skills.resolve()} ({len(pack)} skills)")
    print(f"game:  {game_skills.resolve()} ({len(game)} skills)")
    print()

    def dump(title: str, items: list[str]) -> None:
        print(f"## {title} ({len(items)})")
        if not items:
            print("(none)")
        else:
            for name in items:
                print(f"- {name}")
        print()

    dump("only-in-pack", only_pack)
    dump("only-in-game", only_game)
    dump("both", both)
    return 0


if __name__ == "__main__":
    sys.exit(main())
