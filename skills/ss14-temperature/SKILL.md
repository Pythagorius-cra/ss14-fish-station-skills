---
name: ss14-temperature
description: "TemperatureSystem damage and how it differs from chemical minTemp and atmos hotspots. Use when heat, cold, or fire damage changes."
type: knowledge
lifecycle: active
---

# Temperature

Server `TemperatureSystem` extends `SharedTemperatureSystem` and applies heat/cold damage via the `.Damage` partial. Atmos tile hotspots and gas `minTemp` live under `ss14-atmos-system`. Chemistry solution temperature uses entity-effect systems, not mob `TemperatureComponent` shortcuts.

## Timeless rules

1. Change mob heat through `ChangeHeat` / `ConductHeat` — not by writing atmos moles as a burn shortcut.
2. Keep damage thresholds on `TemperatureDamageComponent` / prototypes; damage runs on the server Damage partial.
3. Distinguish tile gas temperature (atmos) from entity `TemperatureComponent` from chemistry `minTemp` on reactions.
4. Fish gas-range temperature filter is its own system — do not edit `AtmosphereSystem.Hotspot` to change that machine (`ss14-atmos-system`).
5. Prefer `PopupEntity` for player-facing heat/cold feedback when needed.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Shared heat API | `Content.Shared/Temperature/Systems/SharedTemperatureSystem.cs` — `ChangeHeat`, `ConductHeat` |
| Server damage | `Content.Server/Temperature/Systems/TemperatureSystem.Damage.cs` |
| Components | `TemperatureComponent`, `TemperatureDamageComponent`, `TemperatureSpeedComponent` |
| Effect adjust / conditions | `AdjustTemperatureEntityEffectsSystem`, `TemperatureEntityConditionSystem` |
| Fish gas temp filter | `Content.Server/_Fish/Atmos/Filter/GasRangeTemperatureFilterSystem.cs` |
| ≠ puddles | `ss14-fluids` — evaporation is not mob temperature |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Temperature/Systems/SharedTemperatureSystem.cs` | Conduct/change heat |
| `Content.Server/Temperature/Systems/TemperatureSystem.cs` | Server update / map init |
| `Content.Server/Temperature/Systems/TemperatureSystem.Damage.cs` | Damage + alerts |
| `Content.Shared/Temperature/Components/TemperatureComponent.cs` | Mob/object temperature |
| `Content.Shared/Temperature/Components/TemperatureDamageComponent.cs` | Damage thresholds |
| `Content.Shared/Temperature/Components/TemperatureSpeedComponent.cs` | Speed modifiers |
| `Content.Shared/Temperature/TemperatureEvents.cs` | Temperature events |
| `Content.Shared/Temperature/TemperatureHelpers.cs` | Helpers |
| `Content.Server/Temperature/Components/InternalTemperatureComponent.cs` | Internal temp |
| `Content.Shared/EntityEffects/Effects/AdjustTemperatureEntityEffectsSystem.cs` | Effect adjust |
| `Content.Shared/EntityConditions/Conditions/TemperatureEntityConditionSystem.cs` | Effect conditions |
| `Content.Server/_Fish/Atmos/Filter/GasRangeTemperatureFilterSystem.cs` | Fish gas temp filter |
| `Content.Shared/_Fish/Atmos/SharedGasRangeTemperatureFilterComponent.cs` | Fish shared filter |

## Public API

From `SharedTemperatureSystem`:

```csharp
public float ConductHeat<T>(Entity<TemperatureComponent?> entity, ref T heatContainer, float deltaT, float heatTransferMod = 1f, bool ignoreHeatResistance = false) where T : IHeatContainer
public float ConductHeat(Entity<TemperatureComponent?> entity, float temperature, float deltaT, float heatTransferMod = 1f, bool ignoreHeatResistance = false)
public float ChangeHeat(Entity<TemperatureComponent?> entity, float heatAmount, bool ignoreHeatResistance = false)
```

Damage partial constants (`TemperatureSystem.Damage.cs`):

- `ShouldUpdateDamage` — `HashSet<Entity<TemperatureDamageComponent>>`
- `TemperatureAlertCategory` = `"Temperature"`
- `MaxTemperatureAlertSeverity` = `3`
- `MinAlertTemperatureScale` = `0.33f`

Admin atmos commands `SetTemperatureCommand` / `SetAtmosTemperatureCommand` set tile/gas temperature, not mob `TemperatureComponent` directly.

## Fish-specific notes

Fish gas range temperature filter is `GasRangeTemperatureFilterSystem` under `_Fish/Atmos/Filter`. Client BUI: `GasRangeTemperatureFilterBoundUserInterface`. Do not edit `AtmosphereSystem.Hotspot` to change that machine — use the Fish filter system.

## MUST

1. Change mob heat through `ChangeHeat` / `ConductHeat`, not by writing atmos moles as a burn shortcut.
2. Keep damage thresholds on `TemperatureDamageComponent` / prototypes.
3. Distinguish tile gas temperature (atmos) from entity `TemperatureComponent`.

## MUST NOT

1. Editing only a client temperature visualizer for server damage.
2. Treating puddle evaporation as mob temperature (`ss14-fluids`).
3. Mixing chemistry `ReactionPrototype` `minTemp` with atmos `GasReactionPrototype`.

## Related skills

- `ss14-atmos-system` — AtmosphereSystem, hotspots, Fish filter
- `ss14-fluids` — puddles / evaporation
- `ss14-medical` — damage treatment after burns/cold
- `ss14-chemistry` — solution temperature effects
- `ss14-clothing` — insulation / magboots vs heat resistance
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent temperature APIs

## Antipatterns

- Ignoring insulation / heat-resistance clothing modifiers (`ignoreHeatResistance`).
- Double-applying atmos hotspot damage and `TemperatureSystem` damage without checking pipelines.
- Asserting temperature damage in a test on the same tick as spawn without running the damage update path.
