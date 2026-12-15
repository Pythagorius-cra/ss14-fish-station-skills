---
name: ss14-salvage
description: "Salvage magnets, expeditions, and ExpeditionMobSystem HTN vision boosts. Use when an expedition map or salvage console changes."
type: knowledge
lifecycle: active
---

# Salvage and expeditions

`Content.Server/Salvage/SalvageSystem.cs` is partial. The other files are `SalvageSystem.Runner.cs`, `SalvageSystem.Magnet.cs`, and `SalvageSystem.ExpeditionConsole.cs`. Magnet UI state types include `SalvageMagnetBoundUserInterfaceState`.

Fish expedition AI is `Content.Server/_Fish/Salvage/ExpeditionMobSystem.cs`. `BoostMobVision(EntityUid mapUid)` multiplies blackboard keys `VisionRadius` and `AggroVisionRadius` by `RadiusMultiplier` (`1.5f`) up to `RadiusCap` (`35f`). It enumerates with `AllEntityQuery<HTNComponent, TransformComponent>()` because the map is paused when mobs have just spawned. The comment says to call it once.

The test is `Content.IntegrationTests/Tests/_Fish/Salvage/ExpeditionMobsTest.cs`.

PR #681's `FishNpcBrain` is not this system and is not on master. Expedition mobs still run HTN. The boost only changes two blackboard floats.

## Related skills

- `ss14-npc-system` — HTN on master; FishNpcBrain #681 open
- `ss14-shuttles` — CanFTL, docking, ObrCallSystem
- `ss14-game-rules` — GameTicker, antag selection

## Antipatterns

- Calling `BoostMobVision` from `Update`. Radii scale again if `ScaleRadius` is not guarded.
- Using `EntityQueryEnumerator` and missing paused mobs, then spawning a second set.
- Raising the cap above `35f` to affect pirates. The cap exists so large pirate radii stay put.
- Replacing `HTNComponent` on expedition prototypes while the boost still queries that component.
