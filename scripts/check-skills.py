#!/usr/bin/env python3
"""Lint the ss14 fish-station skills pack for structural integrity.

Fails (exit 1) when:
  - a skills/*/ directory is missing SKILL.md
  - SKILL.md lacks a ``## Related skills`` section
  - Related section has dangling ``ss14-*`` refs (no matching skills/ dir)
  - YAML frontmatter is missing ``name`` or ``description``
  - line count is below --fail-lines (default 55)

Warns (exit 0 unless --strict-warn) when line count is below --warn-lines
(default 70).

Optional banned-phrase checks (enabled by default; disable with
``--no-banned``) are deliberately low false-positive:

  - ``PopupClient``: only fails inside ``## MUST`` (not ``## MUST NOT``)
    when the line recommends *using* it without obsolete/forbid context.
  - ``Ss14 Prediction Safety`` / ``fish.pg_``: only fails inside ``## MUST``
    when the line presents them as something to use/rely on (negated /
    "do not invent" wording is ignored).

Usage:
  python3 scripts/check-skills.py
  python3 scripts/check-skills.py --skills-dir skills --fail-lines 55 --warn-lines 70
  python3 scripts/check-skills.py --no-banned
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL_ID_RE = re.compile(r"`(ss14-[a-z0-9-]+)`")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
NAME_RE = re.compile(r"^name:\s*(.+?)\s*$", re.MULTILINE)
DESC_RE = re.compile(r"^description:\s*(.+?)\s*$", re.MULTILINE)
RELATED_HEADING = "## Related skills"
# Match ## MUST but not ## MUST NOT
MUST_SECTION_RE = re.compile(
    r"^## MUST(?! NOT)\s*\n(.*?)(?=^## |\Z)",
    re.MULTILINE | re.DOTALL,
)

# Positive recommendation of obsolete PopupClient inside MUST.
POPUP_USE_RE = re.compile(
    r"(?i)\b("
    r"use\s+`?PopupClient`?"
    r"|prefer\s+`?PopupClient`?"
    r"|call\s+`?PopupClient`?"
    r"|via\s+`?PopupClient`?"
    r"|with\s+`?PopupClient`?"
    r"|`?PopupClient`?\s+for\s+(?:new|fail|deny|player)"
    r")\b"
)
POPUP_SAFE_CONTEXT_RE = re.compile(
    r"(?i)\b("
    r"obsolete|forbidden|forbid|do\s+not|don't|must\s+not|never|"
    r"not\s+obsolete|instead\s+of|rather\s+than|avoid|banned"
    r")\b"
)

# Hallucinated CI / CVar names presented as things to use.
PREDICTION_SAFETY_RE = re.compile(r"Ss14 Prediction Safety")
FISH_PG_RE = re.compile(r"fish\.pg_")
NEGATION_RE = re.compile(
    r"(?i)\b("
    r"no|not|never|don't|do\s+not|must\s+not|avoid|invent|invented|"
    r"false|myth|wrong|incorrect|hallucin|there\s+is\s+no|"
    r"does\s+not\s+exist|without|≠|!="
    r")\b"
)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument(
        "--skills-dir",
        type=Path,
        default=None,
        help="Path to skills/ (default: <repo>/skills)",
    )
    p.add_argument(
        "--warn-lines",
        type=int,
        default=70,
        help="Warn when SKILL.md has fewer than this many lines (default: 70)",
    )
    p.add_argument(
        "--fail-lines",
        type=int,
        default=55,
        help="Fail when SKILL.md has fewer than this many lines (default: 55)",
    )
    p.add_argument(
        "--no-banned",
        action="store_true",
        help="Skip optional banned-phrase checks",
    )
    p.add_argument(
        "--strict-warn",
        action="store_true",
        help="Treat line-count warnings as failures",
    )
    return p.parse_args()


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def skill_dirs(skills_dir: Path) -> list[Path]:
    return sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith("."))


def extract_related_body(text: str) -> str | None:
    idx = text.find(RELATED_HEADING)
    if idx < 0:
        return None
    start = idx + len(RELATED_HEADING)
    rest = text[start:]
    # Next markdown heading at column 0, or EOF
    m = re.search(r"\n## ", rest)
    if m:
        return rest[: m.start()]
    return rest


def related_refs(body: str) -> list[str]:
    # Preserve order, unique for reporting per occurrence context
    return SKILL_ID_RE.findall(body)


def check_frontmatter(text: str) -> list[str]:
    errors: list[str] = []
    m = FRONTMATTER_RE.match(text)
    if not m:
        return ["missing YAML frontmatter (--- ... ---)"]
    fm = m.group(1)
    if not NAME_RE.search(fm):
        errors.append("frontmatter missing `name`")
    if not DESC_RE.search(fm):
        errors.append("frontmatter missing `description`")
    return errors


def must_sections(text: str) -> list[str]:
    return [m.group(1) for m in MUST_SECTION_RE.finditer(text)]


def check_banned_in_must(skill_id: str, text: str) -> list[str]:
    """Low-FP banned phrases: only inside ## MUST (not MUST NOT)."""
    errors: list[str] = []
    for body in must_sections(text):
        for i, line in enumerate(body.splitlines(), start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue

            if POPUP_USE_RE.search(stripped) and not POPUP_SAFE_CONTEXT_RE.search(stripped):
                errors.append(
                    f"{skill_id}: ## MUST recommends PopupClient without obsolete context: {stripped}"
                )

            if PREDICTION_SAFETY_RE.search(stripped) and not NEGATION_RE.search(stripped):
                errors.append(
                    f"{skill_id}: ## MUST references 'Ss14 Prediction Safety' as real: {stripped}"
                )

            if FISH_PG_RE.search(stripped) and not NEGATION_RE.search(stripped):
                errors.append(
                    f"{skill_id}: ## MUST references fish.pg_ as correct naming: {stripped}"
                )
    return errors


def lint_dirs(dirs: list[Path], known: set[str], args: argparse.Namespace) -> tuple[list[str], list[str], int]:
    errors: list[str] = []
    warnings: list[str] = []
    checked = 0

    for skills_dir in dirs:
        for skill_path in skill_dirs(skills_dir):
            checked += 1
            skill_id = skill_path.name
            md_path = skill_path / "SKILL.md"
            if not md_path.is_file():
                errors.append(f"{skill_id}: missing SKILL.md")
                continue

            try:
                text = md_path.read_text(encoding="utf-8")
            except OSError as exc:
                errors.append(f"{skill_id}: cannot read SKILL.md ({exc})")
                continue

            line_count = len(text.splitlines())
            if line_count < args.fail_lines:
                errors.append(
                    f"{skill_id}: line count {line_count} < fail threshold {args.fail_lines}"
                )
            elif line_count < args.warn_lines:
                msg = (
                    f"{skill_id}: line count {line_count} < warn threshold {args.warn_lines}"
                )
                if args.strict_warn:
                    errors.append(msg)
                else:
                    warnings.append(msg)

            for fm_err in check_frontmatter(text):
                errors.append(f"{skill_id}: {fm_err}")

            related = extract_related_body(text)
            if related is None:
                errors.append(f"{skill_id}: missing `{RELATED_HEADING}` section")
            else:
                for ref in related_refs(related):
                    if ref not in known:
                        errors.append(
                            f"{skill_id}: dangling Related ref `{ref}` (no skills/{ref}/ or pack-dev/{ref}/)"
                        )

            if not args.no_banned:
                errors.extend(check_banned_in_must(skill_id, text))

    return errors, warnings, checked


def main() -> int:
    args = parse_args()
    root = repo_root()
    if args.skills_dir is not None:
        dirs = [args.skills_dir]
        if not args.skills_dir.is_dir():
            print(f"ERROR: skills directory not found: {args.skills_dir}", file=sys.stderr)
            return 2
    else:
        dirs = [root / "skills"]
        pack_dev = root / "pack-dev"
        if pack_dev.is_dir():
            dirs.append(pack_dev)
        if not dirs[0].is_dir():
            print(f"ERROR: skills directory not found: {dirs[0]}", file=sys.stderr)
            return 2

    known: set[str] = set()
    for skills_dir in dirs:
        known.update(p.name for p in skill_dirs(skills_dir))

    if not known:
        print(f"ERROR: no skill directories under {', '.join(str(d) for d in dirs)}", file=sys.stderr)
        return 2

    errors, warnings, checked = lint_dirs(dirs, known, args)

    print(f"Checked {checked} skill dirs under {', '.join(str(d) for d in dirs)}")
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if errors:
        print(f"\nFAIL: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1

    print(f"\nOK: {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
