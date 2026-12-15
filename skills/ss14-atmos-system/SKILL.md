---
name: ss14-atmos-system
description: "AtmosphereSystem partials, vents, air alarms, and the Fish grid-welding atmos hook. Use when changing gas simulation or a pipe device."
type: knowledge
lifecycle: active
---

# Atmos

The class comment on `Content.Server/Atmos/EntitySystems/AtmosphereSystem.cs` says this is the SSAir equivalent and that queries go through it. It extends `SharedAtmosphereSystem` and is `sealed partial`.

Partials in `Content.Server/Atmos/EntitySystems/`:

`AtmosphereSystem.API.cs`, `AtmosphereSystem.CVars.cs`, `AtmosphereSystem.Commands.cs`, `AtmosphereSystem.DeltaPressure.cs`, `AtmosphereSystem.ExcitedGroup.cs`, `AtmosphereSystem.Gases.cs`, `AtmosphereSystem.GridAtmosphere.cs`, `AtmosphereSystem.HighPressureDelta.cs`, `AtmosphereSystem.Hotspot.cs`, `AtmosphereSystem.LINDA.cs`, `AtmosphereSystem.Map.cs`, `AtmosphereSystem.Monstermos.cs`, `AtmosphereSystem.Processing.cs`, `AtmosphereSystem.Superconductivity.cs`, `AtmosphereSystem.Utils.cs`.

Fish welding air is `Content.Server/_Fish/Atmos/AtmosphereSystem.GridWelding.cs`. Client fire visuals are `Content.Client/_Fish/Atmos/FireVisualizerSystem.Fish.cs`. The gas-filter window is `Content.Client/_Fish/Atmos/Filter/GasRangeTemperatureFilterBoundUserInterface.cs`.

Devices, not the solver:

- `Content.Server/Atmos/Piping/Unary/EntitySystems/GasVentPumpSystem.cs` and `GasVentPumpComponent`.
- `Content.Server/Atmos/Monitor/Systems/AirAlarmSystem.cs` and `AirAlarmModes.cs`.
- `GasMixtureHolderComponent` holds a mixture on an entity.
- `Content.Shared/Atmos` has the shared gas enums and reactions. `GasReactionPrototype` is separate from chemistry `ReactionPrototype`.

`AtmosphereSystem` already depends on `SharedPhysicsSystem`, `SharedMapSystem`, `NodeContainer` systems, `GasTileOverlaySystem`, and `IParallelManager`. A new fork behavior that needs tile moles should call the API partial instead of iterating `GridAtmosphere` from a second system.

Grid welding tests that touch air are `Content.IntegrationTests/Tests/_Fish/GridWelding/GridWeldingAtmosphereTest.cs`. Other welding tests in that folder cover split, interaction, and regression. Do not "fix" atmos by editing `AtmosphereSystem.LINDA.cs` for a welding bug if `AtmosphereSystem.GridWelding.cs` is the partial that owns it.

## Related skills

- `ss14-temperature` — TemperatureSystem vs atmos hotspots
- `ss14-fluids` — SharedPuddleSystem
- `ss14-device-linking` — signals vs pipes and power
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set
- `ss14-mapping` — FloorTransparent, enableGridCollision

## Antipatterns

- Editing `AtmosphereSystem.Processing.cs` to change one Fish machine. Add a partial under `Content.Server/_Fish/Atmos` or a component on the machine.
- Mixing chemistry `ReactionPrototype` temperatures with `GasReactionPrototype`.
- Spawning a vent in a test and asserting mixture contents on the same tick. The processing partial runs on the atmos tick, not on `SpawnEntity`.
- Assuming the client simulates the tile mixture. Simulation is server-side. The client overlay reads networked appearance.
