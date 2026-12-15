---
name: ss14-fish-npc-brain
description: "DRAFT for open PR #681 FishNpcBrain — Assault/Defense doctrines and modes. NOT on master. Use only when working on that PR branch or documenting the future brain; never describe as shipped."
type: knowledge
lifecycle: draft
---

# FishNpcBrain (OPEN PR `#681` — not on master)

**Status:** open on `makura-games/fish-station`. Master combat AI remains HTN (`ss14-npc-system`). Expedition vision boost (`ExpeditionMobSystem`) **did** land separately (`ss14-salvage`).

If you are editing **master**, stop and use `ss14-npc-system`. If you are on the `#681` branch, this skill is the map.

## Reading order (on the PR branch)

1. This file.
2. In-repo skill on the PR: `.agents/skills/ss14-fish-npc-brain/` (+ `references/modes-and-doctrines.md`, `references/integration.md`).
3. `ss14-npc-system` / `ss14-salvage` for what already shipped.
4. `ss14-anti-hallucination` so you do not paste this into master docs as done.

## Source of truth (PR paths — may be absent on master)

| Piece | Path |
| --- | --- |
| Component | `Content.Shared/_Fish/NPC/FishNpcBrainComponent.cs` |
| System | `Content.Server/_Fish/NPC/FishNpcBrainSystem.cs` |
| Reload helper | `Content.Server/_Fish/NPC/HTN/ReloadGunOperator.cs` (PR touch) |
| Tests | `Content.IntegrationTests/Tests/_Fish/NPC/FishNpcBrainTests.cs`, `NpcRangedCombatTests.cs` |
| Package edits | Pirate/silicon hostile YAML under `Resources/Prototypes/_Sunrise/NPCs/…` with Fish markers |

## Mental model (from component fields on the PR)

```
ActiveNPC + FishNpcBrain
  → evaluate Mode on interval with ModeHysteresis
  → Assault | Defense doctrine tweaks scores
  → Steer + melee/ranged combat comps + reload/search/flee
```

Notable fields (PR):

- `Doctrine`: `Assault` | `Defense`
- `Mode`: idle / hunt / engage ranged / engage melee / reload / search / flee (see PR enums)
- `LastSeenCoordinates` for search after LOS loss
- `ModeHysteresis` default `0.6s`, evaluate interval `0.25s`
- Vision: `VisionRadius` 28, `AggroVisionRadius` 35
- Assault melee commit ~`4.5`; defense hold band `DefenseHoldMin`/`Max` (~5–11)
- `FleeHealthFraction` ~0.2; `SearchTimeoutSeconds` ~8
- Flag to disable vanilla HTN while the brain runs (`DisableHtn` on the PR — call `HTNSystem.SetHTNEnabled` accordingly)

## MUST (only on `#681` work)

1. Opt-in via `FishNpcBrain` component; leave service NPCs on HTN.
2. When disabling HTN, do it explicitly on startup — do not leave two brains fighting.
3. Mode changes only after hysteresis unless forced (dead target, empty gun).
4. Persist last-seen coords; Search uses them.
5. New brain code stays under `_Fish`.

## MUST NOT

1. Merge documentation into master skills as shipped behavior.
2. Rewrite `NPCSteeringSystem` / pathfinding for doctrine work.
3. Call `BoostMobVision` every tick (shipped salvage helper is one-shot).
4. Put `[Dependency] EntityQuery<T>` on HTN operators.

## Related skills

- `ss14-npc-system` — HTN on master; FishNpcBrain #681 open
- `ss14-salvage` — ExpeditionMobSystem vision scaling (shipped)
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
