---
name: ss14-npc-system
description: "HTN planning on Fish Station master, plus ExpeditionMobSystem vision scaling. Use when changing hostile mob AI. FishNpcBrain from PR #681 is not on master."
type: knowledge
lifecycle: active
---

# NPC

Master combat AI is the HTN planner in `Content.Server/NPC/HTN/HTNSystem.cs`. It is server-only. `HTNSystem` subscribes `HTNComponent` to `MobStateChangedEvent`, `MapInitEvent`, `ComponentStartup`, `PlayerAttachedEvent`, and `PlayerDetachedEvent` through `NPCSystem`.

`HTNComponent` (`Content.Server/NPC/HTN/HTNComponent.cs`) requires `rootTask`. The prototype field is an `HTNCompoundTask`. `checkServices` defaults to true and lets services retarget without a new plan. `planCooldown` defaults to `0.45f`. `Plan` is not described as save-game state. The file says full-game serialization is a TODO.

Compound prototypes are `type: htnCompound` via `[Prototype("htnCompound")]` on `HTNCompoundPrototype`. `branches` is required. `AllowRecursion` defaults to false and exists so the compound-recursion integration test can skip a compound that is supposed to recurse. Do not set it to hide a cycle you did not mean to write.

The planner queue is `JobQueue _planQueue = new(0.004)`. Do not plan synchronously inside another entity's `Update`. Operators live under `Content.Server/NPC/HTN/PrimitiveTasks`. They are not `EntitySystem`s, so they must not take `[Dependency] EntityQuery<T>`.

## What is not on master

PR #681 (`FishNpcBrain`, modes Hunt / EngageRanged / EngageMelee / Reload / Search / Flee, Assault and Defense doctrines) is open. `Content.Server/_Fish/NPC/FishNpcBrainSystem.cs` is not in the master tree this skill was checked against. Do not document those modes as shipped, and do not disable `HTNComponent` in new code in order to "hand off" to that brain.

## Expedition vision, which did land

`Content.Server/_Fish/Salvage/ExpeditionMobSystem.cs` scales HTN blackboard radii on an expedition map:

- `RadiusMultiplier` is `1.5f`.
- `RadiusCap` is `35f`. Pirates already sit above the cap and are left alone.
- Keys are the strings `VisionRadius` and `AggroVisionRadius`.
- `BoostMobVision` uses `AllEntityQuery<HTNComponent, TransformComponent>()` because the map is still paused. Call it once after the mobs exist.

The test file is `Content.IntegrationTests/Tests/_Fish/Salvage/ExpeditionMobsTest.cs`.

## Related skills

- `ss14-salvage` — magnet, expeditions, ExpeditionMobSystem
- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates

## Antipatterns

- Writing a second combat brain beside HTN while #681 is unmerged.
- Putting `[Dependency] EntityQuery<T>` on an HTN operator.
- Calling `BoostMobVision` every tick. The multiplier would stack if the method is not idempotent. Read `ScaleRadius` before calling it twice.
- Using `EntityQueryEnumerator` for paused expedition mobs and concluding the map has no AI.
