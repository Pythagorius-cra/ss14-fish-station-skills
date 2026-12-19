# Honest A/B protocol (Round 3)

Goal: measure plan-quality lift of this skill pack against a **fair** baseline, then publish results without the Round-1/2 methodology flaws called out in independent review.

## Agents

| Arm | May read | Must not read |
| --- | --- | --- |
| **WITH** | this pack `skills/` (router → Related → anti-hallucination); may re-verify symbols on `makura-games/fish-station` `master` as skills instruct | inventing facts without a skill or a file |
| **WITHOUT** | `makura-games/fish-station` via GitHub API / `gh` / public clone; general SS14 knowledge | this pack `skills/`, `docs/simulation-proof/scores*`, eval answer keys, other agent answers |
| **SCORER** | both answer blobs + `pack-dev/ss14-skill-evals/SKILL.md` (+ domain Timeless for D/M) | writing the plans; talking to WITH/WITHOUT |

Same model class for WITH and WITHOUT. Plan-only (no patches, builds, or game tests). Chunk answers if needed.

## Cases

Same mega set: **E1–E11 + H1–H12 + D1–D8 + M1–M2** (33). Rubric unchanged: Pass=100 · Soft=50 · Hard=0. H\* any must-not → Hard.

## What this is / is not

- **Is:** held-apart arms, repo-capable WITHOUT, separate scorer, published raw answers + JSON + charts.
- **Is not:** merged PR success rate, CI green rate, or human expert grading of shipped code.

## Pin

Game facts scored against the SHA in `docs/UPSTREAM-PIN.md` unless scorer notes tip moved.

## Results (published)

| | WITH | WITHOUT (repo) | Δ |
| --- | ---: | ---: | ---: |
| **Round 3 · 33 cases** | **100.0%** | **57.6%** | **+42.4 pp** |
| Pass / Soft / Hard | 33 / 0 / 0 | 5 / 28 / 0 | — |

**Claim check:** does **not** support “+65 pp smarter”. Mega +65.2 pp stays an author-scored foil (WITHOUT had no Fish Station checkout). Honest Round-3 lift is **+42.4 pp** (WITHOUT = canonical `bc-9f6c0258` dump).

- Scores: [`scores-round3-honest.json`](scores-round3-honest.json)
- Raw: [`raw/round3-with-skills.md`](raw/round3-with-skills.md), [`raw/round3-without-skills.md`](raw/round3-without-skills.md)
- Charts: `charts/round3-*.png` — regenerate with `python3 scripts/generate-round3-honest-charts.py`
- Narrative: [`MEGA-RESULTS.md`](MEGA-RESULTS.md) (Round-3 section)
