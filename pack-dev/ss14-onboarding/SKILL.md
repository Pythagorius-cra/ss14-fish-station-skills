---
name: ss14-onboarding
description: "First five minutes after installing this Fish Station skill pack: copy skills without overwriting fish-station engine bridges, open the router, anti-hallucination, one sample bug path, PR/CodeRabbit workflow. Use right after install or when an agent does not know where to start."
type: workflow
lifecycle: active
---

# Onboarding (first five minutes)

You just copied this pack. Do **not** start coding yet. Walk the steps below once, then use the router for every real task.

**Why use this pack:** `docs/simulation-proof/` is a **plan-only** exercise (no patches) scored against a rubric. It is **not** measured patch or CI success, and trap-shaped cases overlap `ss14-skill-evals` / `ss14-anti-hallucination` (teaching-to-the-test risk). Read the methodology caveats in `docs/simulation-proof/MEGA-RESULTS.md` and `docs/simulation-proof/HONEST-PROTOCOL.md` before citing any percentage.

## Timeless rules

1. Production install is **copy selected folders from `skills/`** into a user-level or separate-project skills dir. Do **not** copy `pack-dev/` into a fish-station agent. Inside a `makura-games/fish-station` clone, do **not** copy this pack over `.agents/skills` or `.cursor/skills` (engine bridges). Into the game repo, copy only the gameplay domains you need, write the four bridge files from `.agents/skills/AUTHORING_POLICY.md`, then run `check-skill-bridges.ps1` (verify only; it does not create bridges).
2. This pack is a **second source of truth** (Fish gameplay / process) alongside in-repo engine skills (e.g. `ss14-pvs`, `ss14-ecs-systems`). Pack folders that would overwrite engine names are renamed (`ss14-fish-ecs-systems`, `ss14-fish-tests-authoring`) or removed. Game-repo member order still lives at `.agents/skills/ss14-ecs-systems`.
3. Always open **`ss14-skill-router`** by player symptom / problem class before guessing a system name.
4. Never invent CI names, APIs, or “merged” open PRs — read `ss14-anti-hallucination` first.
5. Example fix shape: one player failure → one engine lie → one `Can*` / one partial / one event → tests that lock the contract (`ss14-bugfix-patterns`).
6. Every CodeRabbit thread: commit link **or** explicit `Disagree — leaving as-is` + `Resolving` (`ss14-pr-workflow`). Never silent resolve after a no-op.
7. Longevity is a **design goal**: invariants + re-verify paths, not memorized PR numbers or CI nicknames. Before coding, confirm named symbols on game `master`.

## Minute-by-minute path

### 1) Copy skills (do not overwrite game bridges)

Prefer a **user-level** directory, or a **separate project** that is not a `makura-games/fish-station` clone:

| Agent | Destination for selected folders under `skills/` |
| --- | --- |
| Cursor | `~/.cursor/skills/` or `.cursor/skills/` in a separate project |
| Claude Code | `~/.claude/skills/` or `.claude/skills/` in a separate project |
| Other | usually `~/.agents/skills/` or `.agents/skills/` in a separate project |

Do **not** copy `pack-dev/` (`ss14-onboarding`, `ss14-skill-changelog`, `ss14-skill-evals`) into a production fish-station agent. Those folders are for pack maintainers.

**Inside a fish-station clone, do not copy this pack** over `.agents/skills` or `.cursor/skills` (or the `.agent` / `.claude` / `.github` bridges). Those paths already hold game engine skills. Overwriting them removes the bridges and can collide with engine skill names. If a maintainer adds selected Fish domains into the game repo, copy those folders under unique names, write matching bridge `SKILL.md` files per `.agents/skills/AUTHORING_POLICY.md`, then run `pwsh ./.agents/skills/check-skill-bridges.ps1`. The check script does not create bridges.

Reload / restart the chat if the agent was already open. Confirm `ss14-skill-router/SKILL.md` exists at the destination you actually chose.

### 2) Open the router

Tell the agent: **open `ss14-skill-router`**.

Match a **problem class** row, open that skill, then follow its **Related skills**.

### 3) Anti-hallucination gate

Open `ss14-anti-hallucination` before asserting:

- fake workflow names (`Ss14 Prediction Safety`, …)
- obsolete popups (`PopupClient` / `PopupPredicted` for new code)
- open work as shipped
- wrong CVar class (`fish.pg_*` on `FishCVars`)
- frozen ObrNadzor architecture (“always eye” / “always cameras”) without re-reading the tree

### 4) One sample bug path (hands)

| Step | Open | What to take away |
| --- | --- | --- |
| Symptom | Router → “Hand / Alt transfer…” | Durable class, not the ticket title |
| Hub | `ss14-interaction-system` | `CanHandOff` is the gate |
| Detail | `ss14-virtual-items` + `ss14-bugfix-patterns` | `TryDrop` deletes virtual items; borg module hands ≠ always `Unremoveable` |
| Sanity | `ss14-anti-hallucination` | Do not invent a second transfer helper |

Then stop — you have practiced the loop. Real bugs go back to the router.

### 5) PR / CodeRabbit

Official fish/sunrise pull request: short description + player `:cl:` — `ss14-pr-workflow` and the game repo template. That skill also holds Disagree/Resolving reply templates.

Agree → reply with what changed + commit URL. Decline → `Disagree — leaving as-is` + reason + `Resolving`.

### 6) After fish-station merges

Open `ss14-skill-changelog` and pin the upstream SHA in `docs/UPSTREAM-PIN.md`.

## Related skills


- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — false claims table
- `ss14-pr-workflow` — CI, changelog, CodeRabbit replies
- `ss14-skill-changelog` — refresh after merges
- `ss14-skill-evals` — plan-only self-check (not coding proof)
- `ss14-bugfix-patterns` — durable fix shapes
