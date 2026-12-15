---
name: ss14-atmos-system
description: "AtmosphereSystem partials, vents, air alarms, and the Fish grid-welding atmos hook. Use when changing gas simulation or a pipe device."
type: knowledge
lifecycle: active
---

# Atmos

The class comment on `AtmosphereSystem` says this is the SSAir equivalent and that queries go through it. It extends `SharedAtmosphereSystem` and is `sealed partial`. Simulation is server-side; the client overlay reads networked appearance.

## Timeless rules

1. **Query/mutate tile air through `AtmosphereSystem` API partials**, not by poking `GridAtmosphere` from a second system.
2. **Fish-only atmos behavior belongs in `_Fish` partials** (e.g. GridWelding) — do not edit LINDA/Processing for one machine.
3. **Gas reactions are `GasReactionPrototype`**, not chemistry `ReactionPrototype` / `minTemp`.
4. **Client does not simulate tile mixtures**; overlays read networked appearance.
5. **Tests:** do not assert moles on the same tick as `SpawnEntity` without running atmos processing (`RunProcessingFull` / wait ticks).
6. **PG atmos spike CVar is `pg.incident_atmos_spike`** on `FishCCVars`, not `fish.pg_*`.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Tile API | `AtmosphereSystem.API.cs` — `GetTileMixture`, `InvalidateTile`, `HotspotExpose` |
| Processing helpers | `AtmosphereSystem.BenchmarkHelpers.cs` — `RunProcessingFull` |
| Fish welding air | `Content.Server/_Fish/Atmos/AtmosphereSystem.GridWelding.cs` |
| Fish filter | `Content.Server/_Fish/Atmos/Filter/` |
| PG spike | `pg.incident_atmos_spike` in `FishCCVars` |
| Vents / alarms | `GasVentPumpSystem`, `AirAlarmSystem` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Atmos/EntitySystems/AtmosphereSystem.cs` | Root partial |
| `AtmosphereSystem.API.cs` | Query/mutation API for tiles/mixtures |
| `AtmosphereSystem.BenchmarkHelpers.cs` | `RunProcessingStage`, `RunProcessingFull`, `SetAtmosphereSimulation` |
| `AtmosphereSystem.CVars.cs` | Atmos CVars |
| `AtmosphereSystem.Commands.cs` | Admin commands |
| `AtmosphereSystem.DeltaPressure.cs` | Delta pressure |
| `AtmosphereSystem.ExcitedGroup.cs` | Excited groups |
| `AtmosphereSystem.Gases.cs` | Gas helpers |
| `AtmosphereSystem.GridAtmosphere.cs` | Grid atmosphere |
| `AtmosphereSystem.HighPressureDelta.cs` | High pressure |
| `AtmosphereSystem.Hotspot.cs` | Hotspots / fire |
| `AtmosphereSystem.LINDA.cs` | LINDA solver |
| `AtmosphereSystem.Map.cs` | Map atmosphere |
| `AtmosphereSystem.Monstermos.cs` | Monstermos |
| `AtmosphereSystem.Processing.cs` | Tick processing |
| `AtmosphereSystem.Superconductivity.cs` | Superconductivity |
| `AtmosphereSystem.Utils.cs` | Utilities |
| `Content.Server/_Fish/Atmos/AtmosphereSystem.GridWelding.cs` | Fish welding air |
| `Content.Client/_Fish/Atmos/FireVisualizerSystem.Fish.cs` | Fish fire visuals |
| `Content.Server/Atmos/Piping/Unary/EntitySystems/GasVentPumpSystem.cs` | Vents |
| `Content.Server/Atmos/Monitor/Systems/AirAlarmSystem.cs` | Air alarms |
| `Content.Shared/Atmos/` | Shared gas enums / reactions |

## Public API

Selected methods from `AtmosphereSystem.API.cs`:

```csharp
public bool HasAtmosphere(EntityUid gridUid)
public bool SetSimulatedGrid(EntityUid gridUid, bool simulated)
public bool IsSimulatedGrid(EntityUid gridUid)
public IEnumerable<GasMixture> GetAllMixtures(EntityUid gridUid, bool excite = false)
public void InvalidateTile(Entity<GridAtmosphereComponent?> entity, Vector2i tile)
public GasMixture? GetTileMixture(/* overloads */)
public GasMixture? GetContainingMixture(Entity<TransformComponent?> ent, bool ignoreExposed = false, bool excite = false)
public void HotspotExpose(/* grid/tile overloads */)
public void HotspotExtinguish(EntityUid gridUid, Vector2i tile)
public bool IsHotspotActive(EntityUid gridUid, Vector2i tile)
public bool AddPipeNet / RemovePipeNet
public bool AddAtmosDevice / RemoveAtmosDevice
public ReactionResult ReactTile(EntityUid gridId, Vector2i tile)
```

Benchmark helpers (`AtmosphereSystem.BenchmarkHelpers.cs`):

```csharp
public bool RunProcessingStage(/* grid ent + stage args */)
public void RunProcessingFull(Entity<GridAtmosphereComponent, GasTileOverlayComponent, MapGridComponent, TransformComponent> ent, /* ... */)
public void SetAtmosphereSimulation(Entity<GridAtmosphereComponent> ent, bool simulate)
```

Call the API partial for tile moles instead of iterating `GridAtmosphere` from a second system. Devices (not the solver): `GasVentPumpSystem`, `AirAlarmSystem`, `GasMixtureHolderComponent`. `GasReactionPrototype` ≠ chemistry `ReactionPrototype`.

## Fish-specific notes

Grid welding air lives in `AtmosphereSystem.GridWelding.cs`. Tests: `Content.IntegrationTests/Tests/_Fish/GridWelding/GridWeldingAtmosphereTest.cs` (plus split/interaction/regression tests in that folder). Do not “fix” welding air by editing `AtmosphereSystem.LINDA.cs` if `GridWelding` owns the behavior. Fish gas temperature filter is under `_Fish/Atmos/Filter` (`ss14-temperature`). Performance Guardian atmos spikes use `pg.incident_atmos_spike` on `FishCCVars` (`pg.*`, not `fish.pg_*`).

## MUST

1. Query/mutate tile air through `AtmosphereSystem` API partials.
2. Put Fish-only atmos behavior in `_Fish` partials (e.g. GridWelding), not core LINDA/Processing edits for one machine.
3. Keep gas reactions on `GasReactionPrototype`, not chemistry `ReactionPrototype`.

## MUST NOT

1. Editing `AtmosphereSystem.Processing.cs` to change one Fish machine.
2. Mixing chemistry `minTemp` with atmos hotspot temperature.
3. Asserting mixture contents on the same tick as `SpawnEntity` without running atmos processing (`RunProcessingFull` / wait ticks).

## Related skills

- `ss14-temperature` — mob `TemperatureSystem` vs hotspots
- `ss14-fluids` — puddles / spills
- `ss14-device-linking` — signals vs pipes
- `ss14-power-apc` — powered atmos devices
- `ss14-mapping` — grid welding / collision
- `ss14-cvars-system` — `FishCCVars` `pg.*`
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — CVar naming / partial ownership

## Antipatterns

- Assuming the client simulates the tile mixture.
- Spawning a vent in a test and reading moles before the atmos tick.
- Hardcoding `fish.pg_*` when the CVar is `pg.incident_atmos_spike`.
