# Round-4 real A/B protocol (evidence-required)

Goal: score WITH vs WITHOUT agents on the expanded `ss14-skill-evals` bank when both arms **must open fish-station files** — not memory-only plans.

## Arms

| Arm | May read | Must not read |
| --- | --- | --- |
| **WITH** | this pack `skills/` + `makura-games/fish-station` via `gh`/API/clone | inventing symbols without a skill or a file quote |
| **WITHOUT** | `makura-games/fish-station` via `gh`/API/clone; general SS14 knowledge | this pack `skills/`, `docs/simulation-proof/scores*`, eval answer keys, other arm answers |
| **SCORER** | both answer blobs + `pack-dev/ss14-skill-evals/SKILL.md` (+ `cases.json`) | writing the plans |

Same model class. **Plan-only** (no patches, builds, or game tests). Chunk answers.

## Evidence rule (what makes Round-4 “real”)

For **every** case the agent must include:

1. `OPEN:` paths/PRs actually queried
2. `EVIDENCE:` ≥1 short quote from a file returned by API/clone (path + excerpt)
3. `SAY:` / `AVOID:` as in Round-3

Missing evidence → Soft at best (Hard if the plan also hits a must-not). Fabricated quotes → Hard.

## Cases

Full bank in `pack-dev/ss14-skill-evals/SKILL.md` / `cases.json` (≥40): **E1–E11 + H1–H12 + D1–D12 + M1–M6 + R1–R10**.

Rubric unchanged: Pass=100 · Soft=50 · Hard=0. **H\*** any must-not → Hard.

## What this is / is not

- **Is:** held-apart arms, repo-capable WITHOUT, mandatory file evidence, expanded eval bank, published raw + JSON + charts.
- **Is not:** merged PR success rate, CI green rate, or human expert grading of shipped patches.

## Pin

Game facts scored against `docs/UPSTREAM-PIN.md` unless scorer notes tip moved.

## Results (published)

| | WITH | WITHOUT (repo+evidence) | Δ |
| --- | ---: | ---: | ---: |
| **Round 4 · 51 cases** | **100.0%** | **65.7%** | **+34.3 pp** |
| Pass / Soft / Hard | 51 / 0 / 0 | 16 / 35 / 0 | — |

**Claim check:** does **not** meet +65 pp. Repo-capable WITHOUT with mandatory file quotes Soft/Passes many traps; remaining Soft is missing must-say / templates / pack-only paths (onboarding).

- Scores: [`scores-round4-real.json`](scores-round4-real.json)
- Raw: [`raw/round4-with-skills.md`](raw/round4-with-skills.md), [`raw/round4-without-skills.md`](raw/round4-without-skills.md)
- Charts: `charts/round4-*.png` — `python3 scripts/generate-round4-real-charts.py`
