---
name: ss14-chemistry
description: "Solution containers, reagent adds, and ReactionPrototype temperature. Use when a beaker, transfer, or chemical reaction changes."
type: knowledge
lifecycle: active
---

# Chemistry

Solutions are entities with `SolutionComponent`. The API is `Content.Shared/Chemistry/EntitySystems/SharedSolutionContainerSystem.cs`.

Methods to use:

- `TryGetSolution` for an entity, and overloads that take an `EntProtoId` or an `EntityPrototype` when the solution is still prototype data
- `TryAddReagent` for a `ReagentQuantity`, a prototype id plus `FixedPoint2`, or a `ReagentId`
- `TryTransferSolution`
- `TryAddSolution`
- `TryMixAndOverflow`, which returns the overflow solution when the add passes `overflowThreshold`

Quantities are `FixedPoint2`, not `float`. Temperature is an optional `float?` on `TryAddReagent`. Do not store moles as a raw float on a new component if the rest of the beaker uses `FixedPoint2`.

`Content.Shared/Chemistry/Reaction/ReactionPrototype.cs` is `[Prototype]`. `Reactants` is `Dictionary<ProtoId<ReagentPrototype>, ReactantInfo>`. `MinimumTemperature` is the data field `minTemp` and defaults to `0`. `ConserveEnergy` defaults to true and keeps thermal energy when the reaction runs. Gas reactions are a different type, `GasReactionPrototype`, used by atmos. Do not put a beaker recipe there.

Fish reads reagents from a health analyzer in `Content.Server/_Fish/HealthAnalyzer/HealthAnalyzerSystem.Reagents.cs`. The client pane is `FishHealthAnalyzerControl.Medication.cs`. A new reagent that should show on the scanner has to be visible to that partial, not only to the reaction prototype.

`TryMixAndOverflow` is the spill path when a beaker is full. `Content.Shared/Fluids/SharedPuddleSystem.cs` is what the overflow becomes in the world. Do not delete the overflow solution.

## Related skills

- `ss14-medical` — health analyzer, IPC welding heal
- `ss14-fluids` — SharedPuddleSystem
- `ss14-body` — BodySystem, surgery organs
- `ss14-status-effects` — StatusEffectsSystem / StatusEffectNew

## Antipatterns

- Adding reagents with `float` math and a new solution dictionary. Call `TryAddReagent`.
- A reaction with an empty `Reactants` dictionary. It never runs, and it can still load.
- Using `IRobustRandom` to pick a reaction product in shared code. Both sides mix the same solution during prediction.
- Confusing `minTemp` on a chemical reaction with atmos fire temperature. Hotspots are `AtmosphereSystem.Hotspot.cs`.
