#!/usr/bin/env python3
"""Validate ss14-skill-evals structure so reviewers cannot dismiss missing tests.

Checks:
  - every case has Prompt / Open / Must say / Must not say
  - Open skills exist under skills/ (or are explicitly marked external)
  - case IDs are unique and match expected prefixes
  - must-say / must-not are non-empty
  - Honesty section present
  - dumps a machine-readable cases.json next to SKILL.md when --write-json

Exit 1 on any failure.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HEADER_RE = re.compile(r"^## ((?:E|H|D|M|R)\d+) — (.+)$", re.MULTILINE)
SKILL_REF_RE = re.compile(r"`(ss14-[a-z0-9-]+)`")
FIELD_RE = {
    "prompt": re.compile(r"^\*\*Prompt:\*\* (.+)$", re.MULTILINE),
    "open": re.compile(r"^- \*\*Open:\*\* (.+)$", re.MULTILINE),
    "must_say": re.compile(r"^- \*\*Must say:\*\* (.+)$", re.MULTILINE),
    "must_not_say": re.compile(r"^- \*\*Must not say:\*\* (.+)$", re.MULTILINE),
}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--skills-dir", type=Path, default=Path("skills"))
    p.add_argument("--pack-dev-dir", type=Path, default=Path("pack-dev"))
    p.add_argument(
        "--evals",
        type=Path,
        default=Path("pack-dev/ss14-skill-evals/SKILL.md"),
    )
    p.add_argument("--write-json", action="store_true")
    p.add_argument("--min-cases", type=int, default=40)
    return p.parse_args()


def split_cases(text: str) -> list[tuple[str, str, str]]:
    """Return (id, title, body) for each eval case heading."""
    headers = list(HEADER_RE.finditer(text))
    out: list[tuple[str, str, str]] = []
    for i, h in enumerate(headers):
        start = h.end()
        end = headers[i + 1].start() if i + 1 < len(headers) else text.find("\n## Scoring")
        if end < 0:
            end = len(text)
        out.append((h.group(1), h.group(2).strip(), text[start:end]))
    return out


def main() -> int:
    args = parse_args()
    text = args.evals.read_text(encoding="utf-8")
    errors: list[str] = []

    if "## Honesty" not in text:
        errors.append("missing ## Honesty section")
    if "## Scoring" not in text:
        errors.append("missing ## Scoring section")

    skill_dirs = {p.name for p in args.skills_dir.iterdir() if p.is_dir()}
    if args.pack_dev_dir.is_dir():
        skill_dirs.update(p.name for p in args.pack_dev_dir.iterdir() if p.is_dir())
    cases = []
    seen: set[str] = set()

    for cid, title, body in split_cases(text):
        if cid in seen:
            errors.append(f"{cid}: duplicate id")
        seen.add(cid)
        fields = {}
        for key, cre in FIELD_RE.items():
            m = cre.search(body)
            if not m:
                errors.append(f"{cid}: missing {key}")
                fields[key] = ""
            else:
                fields[key] = m.group(1).strip()
        prompt, open_, must, must_not = (
            fields["prompt"],
            fields["open"],
            fields["must_say"],
            fields["must_not_say"],
        )
        if prompt and len(prompt) < 12:
            errors.append(f"{cid}: prompt too short")
        if must and len(must) < 8:
            errors.append(f"{cid}: must-say empty/short")
        if must_not and len(must_not) < 8:
            errors.append(f"{cid}: must-not empty/short")
        refs = SKILL_REF_RE.findall(open_)
        if open_ and not refs:
            errors.append(f"{cid}: Open has no ss14-* skill refs")
        for ref in refs:
            if ref not in skill_dirs:
                errors.append(f"{cid}: Open references missing skill `{ref}`")
        cases.append(
            {
                "id": cid,
                "title": title,
                "prompt": prompt,
                "open": open_,
                "must_say": must,
                "must_not_say": must_not,
                "open_skills": refs,
            }
        )

    if len(cases) < args.min_cases:
        errors.append(f"only {len(cases)} cases; need >= {args.min_cases}")

    # Required buckets for a hard-to-nitpick suite
    need = {
        "E": 11,
        "H": 12,
        "D": 8,
        "M": 2,
        "R": 6,
    }
    for prefix, n in need.items():
        have = sum(1 for c in cases if c["id"].startswith(prefix))
        if have < n:
            errors.append(f"bucket {prefix}: {have} cases, need >= {n}")

    if args.write_json:
        out = args.evals.parent / "cases.json"
        out.write_text(
            json.dumps(
                {
                    "count": len(cases),
                    "rubric": "Pass=100 Soft=50 Hard=0; H any must-not=Hard",
                    "cases": cases,
                },
                indent=2,
                ensure_ascii=False,
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"wrote {out} ({len(cases)} cases)")

    if errors:
        print(f"FAIL: {len(errors)} problem(s) in {args.evals}")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"OK: {len(cases)} eval cases; all Open skills exist")
    return 0


if __name__ == "__main__":
    sys.exit(main())
