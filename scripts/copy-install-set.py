#!/usr/bin/env python3
"""Copy a skill install set without pulling pack-dev into a fish-station agent."""

from __future__ import annotations

import argparse
import importlib.util
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
PACK_DEV = ROOT / "pack-dev"

DOMAINS: dict[str, list[str]] = {
    "process": [
        "ss14-skill-router",
        "ss14-anti-hallucination",
        "ss14-pr-workflow",
        "ss14-fish-ecs-systems",
        "ss14-fish-tests-authoring",
        "ss14-cvars-system",
        "ss14-bugfix-patterns",
    ],
    "hands": [
        "ss14-buckle",
        "ss14-clothing",
        "ss14-combat-damage",
        "ss14-doafter-system",
        "ss14-emp",
        "ss14-examine",
        "ss14-explosions",
        "ss14-implants",
        "ss14-interaction-system",
        "ss14-paper",
        "ss14-projectiles",
        "ss14-stacks",
        "ss14-status-effects",
        "ss14-storage",
        "ss14-throwing",
        "ss14-verbs",
        "ss14-virtual-items",
        "ss14-weapons-guns",
        "ss14-wielding",
    ],
    "medical": [
        "ss14-body",
        "ss14-botany",
        "ss14-chemistry",
        "ss14-cloning",
        "ss14-fluids",
        "ss14-forensics",
        "ss14-ipc-borg-modules",
        "ss14-medical",
        "ss14-nutrition",
        "ss14-polymorph",
        "ss14-radiation",
        "ss14-species",
        "ss14-temperature",
        "ss14-zombies",
    ],
    "station": [
        "ss14-access",
        "ss14-actions",
        "ss14-alerts",
        "ss14-announcements-system",
        "ss14-cargo",
        "ss14-construction",
        "ss14-device-linking",
        "ss14-disposal",
        "ss14-doors",
        "ss14-fax",
        "ss14-gravity",
        "ss14-guidebook",
        "ss14-holopad",
        "ss14-jukebox",
        "ss14-lathe",
        "ss14-lighting",
        "ss14-mapping",
        "ss14-obr-nadzor",
        "ss14-power-apc",
        "ss14-research",
        "ss14-salvage",
        "ss14-shuttles",
        "ss14-speech-tts",
        "ss14-subfloor",
        "ss14-surveillance",
        "ss14-vending",
        "ss14-wires",
    ],
    "roles": [
        "ss14-achievements",
        "ss14-admin",
        "ss14-anomaly",
        "ss14-blood-cult",
        "ss14-criminal-records",
        "ss14-game-rules",
        "ss14-ghost-roles",
        "ss14-mechs",
        "ss14-mind",
        "ss14-nuke",
        "ss14-pai",
        "ss14-performance-guardian",
        "ss14-preferences",
        "ss14-xenoarchaeology",
    ],
}


def skill_dirs(base: Path) -> list[str]:
    return sorted(p.name for p in base.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())


def resolve_ids(install_set: str, domains: list[str]) -> list[str]:
    if install_set == "user":
        return skill_dirs(SKILLS)
    if install_set == "pack-dev":
        return skill_dirs(PACK_DEV)
    if install_set != "fish-station":
        raise SystemExit(f"unknown set: {install_set}")
    if not domains:
        raise SystemExit("fish-station set requires --domains (process,hands,medical,station,roles)")
    ids: list[str] = []
    seen: set[str] = set()
    for domain in domains:
        if domain not in DOMAINS:
            raise SystemExit(f"unknown domain: {domain}")
        for skill_id in DOMAINS[domain]:
            if skill_id not in seen:
                ids.append(skill_id)
                seen.add(skill_id)
    return ids


def load_bridge_writer():
    path = ROOT / "scripts" / "write-skill-bridges.py"
    spec = importlib.util.spec_from_file_location("write_skill_bridges", path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def maybe_write_bridges(dest: Path, skill_ids: list[str], dry_run: bool) -> bool:
    """Write bridges when dest is a fish-station .agents/skills tree that already has the four bridge roots."""
    dest = dest.resolve()
    if dest.name != "skills" or dest.parent.name != ".agents":
        return False
    game_repo = dest.parent.parent
    writer = load_bridge_writer()
    if not all((game_repo / rel).is_dir() for rel, _, _ in writer.BRIDGES):
        return False
    if dry_run:
        print(f"would write bridges under {game_repo} for {len(skill_ids)} copied skills")
        return True
    rc = writer.write_bridges(game_repo, skill_ids, dry_run=False)
    if rc != 0:
        raise SystemExit(rc)
    return True


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--set", dest="install_set", required=True, choices=["user", "fish-station", "pack-dev"])
    p.add_argument("--domains", default="", help="Comma-separated fish-station domains")
    p.add_argument("--dest", type=Path, required=True)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    domains = [d.strip() for d in args.domains.split(",") if d.strip()]
    ids = resolve_ids(args.install_set, domains)
    source_root = PACK_DEV if args.install_set == "pack-dev" else SKILLS

    missing = [skill_id for skill_id in ids if not (source_root / skill_id / "SKILL.md").is_file()]
    if missing:
        print("missing skills:", ", ".join(missing), file=sys.stderr)
        return 1

    print(f"set={args.install_set} count={len(ids)} dest={args.dest}")
    for skill_id in ids:
        print(f"  {skill_id}")
        if args.dry_run:
            continue
        args.dest.mkdir(parents=True, exist_ok=True)
        target = args.dest / skill_id
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(source_root / skill_id, target)

    if args.install_set == "fish-station":
        wrote = maybe_write_bridges(args.dest, ids, args.dry_run)
        if wrote and args.dry_run:
            print("Dry-run: bridges would be written because the four compatibility trees already exist.")
        elif wrote:
            print("Wrote matching bridge SKILL.md files in .agent/, .claude/, .cursor/, and .github/.")
        else:
            print("check-skill-bridges.ps1 does not create bridges. Before running it:")
            print("  create matching bridge SKILL.md files in .agent/, .claude/, .cursor/, and .github/")
            print("  per fish-station .agents/skills/AUTHORING_POLICY.md")
            print("  or: python3 scripts/write-skill-bridges.py --game-repo <fish-station> --skill <name> ...")
        print("Then verify: pwsh ./.agents/skills/check-skill-bridges.ps1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
