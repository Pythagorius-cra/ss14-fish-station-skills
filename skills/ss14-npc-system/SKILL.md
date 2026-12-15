---
name: ss14-npc-system
description: "HTN planning on Fish Station master, plus ExpeditionMobSystem vision scaling. Use when changing hostile mob AI. FishNpcBrain from PR #681 is not on master."
type: knowledge
lifecycle: active
---

# NPC

Master combat AI is the HTN planner in `HTNSystem` (server-only). Fish expedition maps scale HTN blackboard vision via `ExpeditionMobSystem`. Open PR `#681` (`FishNpcBrain`) is **not** on master — do not document Hunt/Engage/Flee modes as shipped.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/NPC/HTN/HTNSystem.cs` | Planner |
| `Content.Server/NPC/HTN/HTNComponent.cs` | Requires `rootTask` |
| `HTNCompoundPrototype` (`htnCompound`) | Compound branches |
| `Content.Server/NPC/HTN/PrimitiveTasks/` | Operators (not EntitySystems) |
| `Content.Server/_Fish/Salvage/ExpeditionMobSystem.cs` | Vision boost |
| `Content.IntegrationTests/Tests/_Fish/Salvage/ExpeditionMobsTest.cs` | Tests |
| Draft `ss14-fish-npc-brain` | Open #681 docs |

## Public API

From `HTNSystem`:

```csharp
public void SetHTNEnabled(Entity<HTNComponent> ent, bool state, float planCooldown = 0f)
public void Replan(HTNComponent component)
public void UpdateNPC(ref int count, int maxUpdates, float frameTime)
public void ShutdownTask(HTNOperator currentOperator, NPCBlackboard blackboard, HTNOperatorStatus status)
public void ShutdownPlan(HTNComponent component)
public string GetDomain(HTNCompoundTask compound)
```

`HTNComponent`: `checkServices` default true; `planCooldown` default `0.45f`. Planner queue `JobQueue _planQueue = new(0.004)`. Subscribes via `NPCSystem` to mob state / map init / player attach-detach.

From `ExpeditionMobSystem`: `RadiusMultiplier = 1.5f`, `RadiusCap = 35f`, `BoostMobVision(mapUid)` — keys `VisionRadius` / `AggroVisionRadius`; uses `AllEntityQuery` for paused maps.

## Fish-specific notes

Do **not** claim `#681` as merged. Draft skill: `ss14-fish-npc-brain`. Do not disable `HTNComponent` to “hand off” to an unmerged brain. `AllowRecursion` on compounds defaults false — do not set it to hide accidental cycles. Admin HTN debug messages require `AdminFlags.Debug` (`ss14-admin`, `ss14-netcode-system`).

## MUST

1. Plan asynchronously via HTN queue — do not plan synchronously inside another entity's `Update`.
2. Call `BoostMobVision` once after expedition mobs exist.
3. Keep operators free of `[Dependency] EntityQuery<T>`.

## MUST NOT

1. Writing a second combat brain beside HTN while `#681` is unmerged.
2. Calling `BoostMobVision` every tick (read `ScaleRadius` before double-calling).
3. Using `EntityQueryEnumerator` on paused expedition maps and concluding there is no AI.

## Related skills

- `ss14-salvage` — expeditions / magnet
- `ss14-fish-npc-brain` — OPEN PR #681 draft
- `ss14-combat-damage` — combat results
- `ss14-physics-system` — movement/collide
- `ss14-admin` — HTN debug flags
- `ss14-anti-hallucination` — #681 not merged
- `ss14-skill-router` — symptom → skill map

## Antipatterns

- Full-game serialization assumptions on `Plan` (file notes TODO).
- Force-sending all mobs into PVS instead of HTN vision scaling.
