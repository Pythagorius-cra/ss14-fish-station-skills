#!/usr/bin/env python3
"""Self-test write-skill-bridges.py against a fake fish-station tree."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "write-skill-bridges.py"


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        skill = repo / ".agents" / "skills" / "ss14-demo"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text(
            '---\nname: ss14-demo\ndescription: "Demo skill for bridge generation."\n---\n\n# Demo\n',
            encoding="utf-8",
        )
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--game-repo", str(repo), "--skill", "ss14-demo"],
            capture_output=True,
            text=True,
        )
        assert r.returncode == 0, r.stdout + r.stderr

        cursor = (repo / ".cursor/skills/ss14-demo/SKILL.md").read_text(encoding="utf-8")
        agent = (repo / ".agent/skills/ss14-demo/SKILL.md").read_text(encoding="utf-8")
        github = (repo / ".github/skills/ss14-demo/SKILL.md").read_text(encoding="utf-8")
        claude = (repo / ".claude/skills/ss14-demo/SKILL.md").read_text(encoding="utf-8")

        source = "../../../.agents/skills/ss14-demo/SKILL.md"
        for text in (cursor, agent, github, claude):
            assert "name: ss14-demo" in text
            assert 'description: "Demo skill for bridge generation."' in text
            assert source in text
        assert "metadata:" not in cursor
        assert "metadata:" not in claude
        assert f'source_skill: "{source}"' in agent
        assert f'source_skill: "{source}"' in github

    print("OK: test_write_skill_bridges.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
