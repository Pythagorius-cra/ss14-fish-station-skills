---
name: ss14-salvage
description: "Salvage magnets, expeditions, and ExpeditionMobSystem HTN vision boosts. Use when an expedition map or salvage console changes."
type: knowledge
lifecycle: active
---

# Salvage

Salvage magnets/expeditions are server `SalvageSystem` partials. Fish `ExpeditionMobSystem` scales HTN vision radii on expedition maps after mobs exist. Do **not** force-send every mob into PVS (`ss14-surveillance`, `ss14-salvage`).

## Timeless rules

1. Boost expedition vision through `BoostMobVision` after spawn — once, not every tick.
2. Keep mob AI on HTN until a merged replacement exists (confirm with `rg FishCombatBrain` / `gh pr view` — do not treat unmerged work as shipped).
3. Magnet/console logic stays in `SalvageSystem` partials — do not invent `StartExpedition` without reading them.
4. Prefer `AllEntityQuery` patterns on paused expedition maps over concluding “no AI” from a paused enumerator.
5. Expedition temperature modifiers are salvage mods — not mob `TemperatureSystem` shortcuts.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Salvage/SalvageSystem.cs` | Root (`SharedSalvageSystem`) |
| Partials | `SalvageSystem.Expeditions.cs`, `.ExpeditionConsole.cs`, `.Magnet.cs`, `.Runner.cs` |
| Mission spawn job | `Content.Server/Salvage/SpawnSalvageMissionJob.cs` — calls `BoostMobVision` |
| Fish vision | `Content.Server/_Fish/Salvage/ExpeditionMobSystem.cs` |
| Tests | `Content.IntegrationTests/Tests/_Fish/Salvage/ExpeditionMobsTest.cs` |

Re-find entry points: `rg partial class SalvageSystem Content.Server/Salvage` and `rg BoostMobVision`. Do not invent a `StartExpedition` name — read the console/magnet partials.

## Expedition vision API

```csharp
public const float RadiusMultiplier = 1.5f;
public const float RadiusCap = 35f;
public void BoostMobVision(EntityUid mapUid)
```

Scale: `Min(radius * RadiusMultiplier, Max(radius, RadiusCap))`. Keys: `VisionRadius`, `AggroVisionRadius`. Uses `AllEntityQuery` because the map may be paused.

## Procedures

1. **Magnet / console behavior** — edit the matching `SalvageSystem.*` partial; keep FTL/shuttle concerns linked to `ss14-shuttles`.
2. **After mobs spawn** — ensure `BoostMobVision(mapUid)` runs once (today from `SpawnSalvageMissionJob`).
3. **AI ownership** — leave HTN enabled on master until a merged replacement exists on the tree.
4. **Expedition modifiers** (temperature etc.) — salvage mod data, not shortcuts through mob `TemperatureSystem` (`ss14-temperature`).
5. **Maps** — expedition layouts / tiles follow `ss14-mapping` rules.

## MUST

1. Boost expedition vision through `BoostMobVision` after spawn.
2. Keep mob AI on HTN until a merged replacement exists.
3. Use salvage systems for magnet/expedition console behavior.

## MUST NOT

1. Calling `BoostMobVision` every tick.
2. `AddForceSend` on every expedition mob.
3. Documenting unmerged CombatBrain / FishNpcBrain modes as shipped.
4. Using `EntityQueryEnumerator` on paused maps and concluding there is no AI.

## How to re-verify

| Concern | Search |
| --- | --- |
| System partials | `rg "partial class SalvageSystem" Content.Server/Salvage` |
| Vision boost | `rg BoostMobVision Content.Server` |
| Constants | `RadiusMultiplier` / `RadiusCap` on `ExpeditionMobSystem` |
| CombatBrain / open brain PRs | `rg FishCombatBrain Content.Server Content.Shared` + `gh pr list --search CombatBrain` |

If magnet/FTL fails, check `ss14-shuttles` before rewriting AI.

## Invariants

- Expedition AI remains HTN on master until a merged replacement exists on the tree.
- Vision scaling is a one-shot map pass, not a per-tick buff.
- Magnet/console logic stays in `SalvageSystem` partials; shuttle FTL stays in shuttle systems.

## Related skills


- `ss14-surveillance` — do not force-send mobs
- `ss14-shuttles` — salvage shuttle FTL
- `ss14-mapping` — expedition maps
- `ss14-temperature` — do not confuse expedition mods with mob temp
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent CombatBrain as shipped

## Antipatterns

- Mixing salvage temperature mods with mob `TemperatureSystem` incorrectly.
- Filing magnet/FTL bugs only under “salvage AI” without checking shuttles.
