#!/usr/bin/env python3
"""Self-tests for validate-skill-evals.py (no pytest required)."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate-skill-evals.py"


def run(args: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=cwd or ROOT,
        capture_output=True,
        text=True,
    )


def test_repo_evals_ok() -> None:
    r = run(["--min-cases", "40", "--write-json"])
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OK:" in r.stdout
    cases = ROOT / "pack-dev/ss14-skill-evals/cases.json"
    assert cases.exists()
    text = cases.read_text(encoding="utf-8")
    assert '"count": 51' in text or '"id": "R10"' in text


def test_missing_skill_fails() -> None:
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        skills = root / "skills"
        (skills / "ss14-only").mkdir(parents=True)
        (skills / "ss14-only" / "SKILL.md").write_text("---\nname: x\ndescription: y\n---\n", encoding="utf-8")
        evals = skills / "ss14-skill-evals"
        evals.mkdir()
        (evals / "SKILL.md").write_text(
            """# t

## Honesty
x

## E1 — Bad open

**Prompt:** Something long enough here.

- **Open:** `ss14-missing-skill` → `ss14-only`
- **Must say:** something long enough
- **Must not say:** something else long enough

## Scoring
x
""",
            encoding="utf-8",
        )
        # also need enough cases — expect fail on missing skill + min count
        r = run([
            "--skills-dir", str(skills),
            "--pack-dev-dir", str(root / "pack-dev"),
            "--evals", str(evals / "SKILL.md"),
            "--min-cases", "1",
        ])
        assert r.returncode == 1
        assert "missing skill" in r.stdout


def main() -> int:
    test_repo_evals_ok()
    test_missing_skill_fails()
    print("OK: test_validate_skill_evals.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
