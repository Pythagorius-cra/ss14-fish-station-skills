---
name: ss14-fish-npc-brain
description: "DRAFT for open PR #681 FishNpcBrain — Assault/Defense doctrines and modes. NOT on master. Use only when working on that PR branch or documenting the future brain; never describe as shipped."
type: knowledge
lifecycle: draft
---

# FishNpcBrain — **DRAFT / UNMERGED** (`#681`)

> **STATUS: OPEN PR — NOT ON `master`.**  
> If you are editing **master**, stop. Use `ss14-npc-system` (HTN).  
> Re-check before every use: `gh pr view 681 --repo makura-games/fish-station --json state,mergedAt`  
> and `rg FishNpcBrain Content.Shared Content.Server` on your checkout.

**Shipped separately (may already be on master):** expedition vision boost via `ExpeditionMobSystem` — see `ss14-salvage`. Do not conflate that with NpcBrain.

## Timeless rules (even after merge — still verify)

1. Opt-in via an explicit brain component; leave service NPCs on HTN unless intentionally migrated.
2. When disabling HTN, do it explicitly on startup — never leave two brains fighting.
3. Mode changes respect hysteresis unless forced (dead target, empty gun, etc.).
4. Persist last-seen coordinates for search after LOS loss.
5. New brain code stays under `_Fish`.
6. Do not put `[Dependency] EntityQuery<T>` on HTN operators.
7. Do not call one-shot vision boosters every tick.

Until merge, treat every field name and default below as **PR-branch snapshot**, not master fact.

## How to re-verify (PR branch or after merge)

| Piece | Path / search |
| --- | --- |
| Component | `Content.Shared/_Fish/NPC/FishNpcBrainComponent.cs` |
| System | `Content.Server/_Fish/NPC/FishNpcBrainSystem.cs` |
| HTN touch | `Content.Server/_Fish/NPC/HTN/ReloadGunOperator.cs` |
| Tests | `Content.IntegrationTests/Tests/_Fish/NPC/` — `FishNpcBrain*`, ranged combat |
| In-repo skill on the PR | `.agents/skills/ss14-fish-npc-brain/` (+ `references/`) |
| Package YAML | Fish markers under `Resources/Prototypes/_Sunrise/NPCs/…` hostile packs |
| Master combat AI | `Content.Server/NPC/HTN/` — remains the shipped path until this merges |

## Mental model (from PR component fields — re-read enums)

```
ActiveNPC + FishNpcBrain
  → evaluate Mode on interval with ModeHysteresis
  → Assault | Defense doctrine tweaks scores
  → Steer + melee/ranged combat comps + reload/search/flee
```

**Current snapshot on `#681` (re-open component; numbers rot):** doctrines `Assault` | `Defense`; modes idle / hunt / engage ranged / melee / reload / search / flee; hysteresis / evaluate interval; vision radii; assault melee commit distance; defense hold band; flee health fraction; search timeout; flag to disable vanilla HTN while the brain runs (`DisableHtn` / `HTNSystem.SetHTNEnabled` — confirm exact API on the branch).

## MUST (only on `#681` work, or post-merge if still true)

1. Opt-in component; leave service NPCs on HTN.
2. Explicit HTN disable when brain owns combat.
3. Hysteresis unless forced transitions.
4. Persist last-seen coords for Search.
5. Keep code under `_Fish`.

## MUST NOT

1. Document this as shipped master behavior in other skills or PR text.
2. Rewrite `NPCSteeringSystem` / pathfinding for doctrine work.
3. Call `BoostMobVision` every tick (shipped salvage helper is one-shot).
4. Put `[Dependency] EntityQuery<T>` on HTN operators.

## After merge (checklist for whoever updates skills)

- [ ] Flip this skill `lifecycle` from `draft` to `active` only after `mergedAt` is set.
- [ ] Remove “absent on master” claims from `ss14-anti-hallucination` / `ss14-pr-workflow`.
- [ ] Re-read component defaults; replace snapshot numbers with path + search cues if they churn.
- [ ] Confirm HTN disable API and hostile prototype markers still match.

## Related skills

- `ss14-npc-system` — HTN on master; FishNpcBrain #681 open
- `ss14-salvage` — ExpeditionMobSystem vision scaling (shipped)
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit templates
