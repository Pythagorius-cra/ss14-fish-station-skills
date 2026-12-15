---
name: ss14-temperature
description: "TemperatureSystem damage and how it differs from chemical minTemp and atmos hotspots. Use when heat, cold, or fire damage changes."
type: knowledge
lifecycle: active
---

# Temperature

Entity temperature damage is `Content.Server/Temperature/Systems/TemperatureSystem.cs` and `TemperatureSystem.Damage.cs`. Artifact temperature triggers are `XATTemperatureSystem` and `XAETemperatureSystem` under xenoarchaeology. They are not the mob temperature system.

Chemical reactions use `ReactionPrototype.MinimumTemperature` (`minTemp`). Atmos fire uses `AtmosphereSystem.Hotspot.cs`. A puddle on fire is still a solution plus a hotspot. Do not store mob body temperature on the solution.

IPC heat damage is still `DamageableSystem` with the species modifier. `FishWeldingHealable` is the repair path the IPC YAML comment describes for burns from cable, not a temperature immunity.

`FishIpcModuleNightVision` is described as a heat overlay. That is the thermal vision client overlay, not `TemperatureSystem`.

## Related skills

- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding
- `ss14-fluids` — SharedPuddleSystem
- `ss14-medical` — health analyzer, IPC welding heal

## Antipatterns

- Applying hotspot damage from `TemperatureSystem.Damage.cs` and from atmos fire for the same tile.
- Using `float` reagent temperature as body temperature without the temperature component.
- Cancelling do-afters from temperature damage without checking `interruptsDoAfters`. The damage API already has the flag.
