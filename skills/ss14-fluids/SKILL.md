---
name: ss14-fluids
description: "SharedPuddleSystem spill, evaporation, and overflow from chemistry. Use when a puddle, spill, or evaporation change is needed."
type: knowledge
lifecycle: active
---

# Fluids

`Content.Shared/Fluids/SharedPuddleSystem.cs` is partial: `SharedPuddleSystem.Spillable.cs` and `SharedPuddleSystem.Evaporation.cs`.

Chemistry overflow uses `SharedSolutionContainerSystem.TryMixAndOverflow`. The overflowing `Solution` is what should be spilled. Do not drop it on the floor as a new reagent entity without the puddle system.

Fish has `Content.Shared/_Fish/Fluids/Components/SuperCleanFoamComponent.cs` for a foam variant. Behavior for that component belongs next to it, not in `AtmosphereSystem`.

Puddles are entities. They use solutions (`FixedPoint2`) the same way beakers do. Evaporation is the evaporation partial, not a `TimedDespawnComponent`, unless the component you are editing already uses a despawn. Spent casings use `TimedDespawnComponent`. Puddles should not copy that timer.

## Related skills

- `ss14-chemistry` — solutions and ReactionPrototype
- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding
- `ss14-temperature` — TemperatureSystem vs atmos hotspots

## Antipatterns

- Deleting a puddle in `TryAddReagent`. Overflow is a separate solution.
- Using atmos moles for a spilled reagent. Atmos is `GasMixture`. Puddles are `Solution`.
- Predicted deletion of a puddle the server still simulates.
