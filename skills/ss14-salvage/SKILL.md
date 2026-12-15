---
name: ss14-salvage
description: "Salvage magnets, expeditions, and ExpeditionMobSystem HTN vision boosts. Use when an expedition map or salvage console changes."
type: knowledge
lifecycle: active
---

# Salvage

Salvage magnets/expeditions are server salvage systems. Fish `ExpeditionMobSystem` scales HTN vision radii on expedition maps after mobs exist. Do **not** force-send every mob into PVS (`ss14-pvs-system`, `ss14-npc-system`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Salvage/SalvageSystem.cs` | Salvage root |
| Salvage expedition / magnet systems under `Content.Server/Salvage/` | Expeditions |
| `Content.Server/_Fish/Salvage/ExpeditionMobSystem.cs` | Vision boost |
| `Content.IntegrationTests/Tests/_Fish/Salvage/ExpeditionMobsTest.cs` | Tests |
| Shared salvage modifiers (temperature etc.) | Expedition mods |

## Public API

`SalvageSystem` initializes/updates salvage flows — read partials beside it for magnet/expedition entry points before inventing `StartExpedition` names.

From `ExpeditionMobSystem`:

```csharp
public const float RadiusMultiplier = 1.5f;
public const float RadiusCap = 35f;
public void BoostMobVision(EntityUid mapUid)
```

Scale formula: `Min(radius * RadiusMultiplier, Max(radius, RadiusCap))` — radii already above the cap stay put. Keys: `VisionRadius`, `AggroVisionRadius`. Uses `AllEntityQuery` because the map may be paused.

## Fish-specific notes

PR `#681` FishNpcBrain is **not** on master — do not disable HTN to hand off to it (`ss14-npc-system`, `ss14-anti-hallucination`). Call `BoostMobVision` once after mobs exist; do not stack every tick.

## MUST

1. Boost expedition vision through `BoostMobVision` after spawn.
2. Keep mob AI on HTN until a merged replacement exists.
3. Use salvage systems for magnet/expedition console behavior.

## MUST NOT

1. Calling `BoostMobVision` every tick.
2. `AddForceSend` on every expedition mob.
3. Documenting open `#681` brain modes as shipped.

## Related skills

- `ss14-npc-system` — HTN + open #681 warning
- `ss14-pvs-system` — do not force-send mobs
- `ss14-shuttles` — salvage shuttle FTL
- `ss14-mapping` — expedition maps
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — #681 not merged
- `ss14-fish-npc-brain` — draft open PR skill

## Notes for agents

- Expedition temperature modifiers are salvage mods — not mob `TemperatureSystem` shortcuts.
- Keep HTN enabled; open `#681` brain is draft-only (`ss14-fish-npc-brain`).
- Cross-link `ss14-shuttles` when magnet/FTL bugs are misfiled under salvage AI.

## Antipatterns

- Using `EntityQueryEnumerator` on paused expedition maps and concluding there is no AI.
- Mixing salvage temperature mods with mob `TemperatureSystem` incorrectly.
