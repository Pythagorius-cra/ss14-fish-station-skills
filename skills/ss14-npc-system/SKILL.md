---
name: ss14-npc-system
description: "HTN planning on Fish Station master, plus ExpeditionMobSystem vision scaling. Use when changing hostile mob AI. FishNpcBrain from PR #681 is not on master."
type: knowledge
lifecycle: active
---

# NPC

Master combat AI is the HTN planner in `HTNSystem` (server-only). Fish expedition maps scale HTN blackboard vision via `ExpeditionMobSystem`. Open PR `#681` (`FishNpcBrain`) is **not** on master — do not document Hunt/Engage/Flee modes as shipped. Draft skill: `ss14-fish-npc-brain`.

## Timeless rules

1. Plan asynchronously via the HTN job queue — never synchronously inside another entity’s `Update`.
2. Keep operators free of `[Dependency] EntityQuery<T>` — use blackboard / `IEntityManager` outside `EntitySystem`.
3. Call `BoostMobVision` once after expedition mobs exist — not every tick.
4. Do not disable `HTNComponent` to “hand off” to an unmerged brain.
5. Confirm `#681` still open before documenting FishNpcBrain as master.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/NPC/HTN/HTNSystem.cs` | Planner / enable / replan / update |
| `Content.Server/NPC/HTN/HTNComponent.cs` | Requires `rootTask`; `checkServices`, `planCooldown` |
| `HTNCompoundPrototype` (`htnCompound`) | Compound branches; `AllowRecursion` defaults **false** |
| `Content.Server/NPC/HTN/PrimitiveTasks/` | Operators (not EntitySystems) |
| `Content.Server/_Fish/Salvage/ExpeditionMobSystem.cs` | Vision boost on expedition maps |
| `Content.IntegrationTests/Tests/_Fish/Salvage/ExpeditionMobsTest.cs` | Vision scaling tests |

Re-find: `rg SetHTNEnabled\|BoostMobVision Content.Server/NPC Content.Server/_Fish/Salvage`. Confirm `#681` with `gh pr view 681 --repo makura-games/fish-station`.

## Public API (`HTNSystem`)

```csharp
public void SetHTNEnabled(Entity<HTNComponent> ent, bool state, float planCooldown = 0f)
public void Replan(HTNComponent component)
public void UpdateNPC(ref int count, int maxUpdates, float frameTime)
public void ShutdownTask(HTNOperator currentOperator, NPCBlackboard blackboard, HTNOperatorStatus status)
public void ShutdownPlan(HTNComponent component)
public string GetDomain(HTNCompoundTask compound)
```

`HTNComponent`: `checkServices` default true; `planCooldown` default `0.45f`. Planner queue: `JobQueue _planQueue = new(0.004)`. Lifecycle hooks go through `NPCSystem` (mob state / map init / player attach-detach).

## Expedition vision (`ExpeditionMobSystem`)

```csharp
public const float RadiusMultiplier = 1.5f;
public const float RadiusCap = 35f;
public void BoostMobVision(EntityUid mapUid)
```

Scale: `Min(radius * RadiusMultiplier, Max(radius, RadiusCap))` — radii already above the cap stay put. Blackboard keys: `VisionRadius`, `AggroVisionRadius`. Uses `AllEntityQuery` because expedition maps may be paused. Call site today: `SpawnSalvageMissionJob` after mobs exist (`ss14-salvage`).

## Procedures

1. **Tweak combat behavior** — change HTN compounds/operators/prototypes; plan asynchronously via the HTN queue (never synchronously inside another entity’s `Update`).
2. **Enable/disable AI** — `SetHTNEnabled`; do not delete `HTNComponent` to “hand off” to an unmerged brain.
3. **Expedition aggro range** — call `BoostMobVision` once after spawn; read `ScaleRadius` before double-calling.
4. **Admin debug** — HTN debug net messages require `AdminFlags.Debug` (`ss14-admin`, `ss14-netcode-system`).
5. **Operators** — keep free of `[Dependency] EntityQuery<T>`; pass blackboard data instead.

## MUST

1. Plan via HTN queue.
2. Boost expedition vision once after mobs exist.
3. Keep `#681` documentation in the draft skill only until merged.

## MUST NOT

1. Writing a second combat brain beside HTN while `#681` is unmerged.
2. Calling `BoostMobVision` every tick.
3. Using `EntityQueryEnumerator` on paused expedition maps and concluding there is no AI.
4. Setting `AllowRecursion: true` to hide accidental compound cycles.

## How to re-verify

1. `gh pr view 681 --repo makura-games/fish-station --json state,mergedAt` — stay draft until merged.
2. `rg SetHTNEnabled\|BoostMobVision Content.Server/NPC Content.Server/_Fish/Salvage`.
3. Confirm `SpawnSalvageMissionJob` (or successor) still calls `BoostMobVision` once after mobs exist.
4. Confirm `AllowRecursion` default remains false on `HTNCompoundPrototype` before enabling it.

## Related skills

- `ss14-salvage` — expeditions / magnet
- `ss14-fish-npc-brain` — OPEN PR #681 draft
- `ss14-combat-damage` — combat results
- `ss14-physics-system` — movement/collide
- `ss14-admin` — HTN debug flags
- `ss14-pvs-system` — do not force-send mobs instead of vision scaling
- `ss14-anti-hallucination` — #681 not merged
- `ss14-skill-router` — symptom → skill map

## Antipatterns

- Full-game serialization assumptions on `Plan` (upstream notes TODO).
- Force-sending all mobs into PVS instead of HTN vision scaling.
- Disabling HTN to await an unmerged NPC brain.
