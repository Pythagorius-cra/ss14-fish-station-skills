---
name: ss14-chemistry
description: "Solution containers, reagent adds, and ReactionPrototype temperature. Use when a beaker, transfer, or chemical reaction changes."
type: knowledge
lifecycle: active
---

# Chemistry

Solutions are entities with `SolutionComponent` under a `SolutionManagerComponent`. The API is `SharedSolutionContainerSystem`. Chemical reactions use `ReactionPrototype` (`minTemp` data field). Gas reactions are `GasReactionPrototype` under atmos — do not put beaker recipes there.

## Timeless rules

1. **Mutate solutions through `SharedSolutionContainerSystem`** (`TryAddReagent`, transfer/mix helpers, `UpdateChemicals`) — not by editing `Solution` lists in place from random systems.
2. **Beaker recipes are `ReactionPrototype`**; gas recipes are `GasReactionPrototype` (`ss14-atmos-system`).
3. **Amounts are `FixedPoint2`**, not raw floats.
4. **YAML `minTemp` maps to reaction temperature fields** — re-read `ReactionPrototype` before inventing property names.
5. **Overflow spills go through puddle/fluid systems** (`ss14-fluids`), not silent deletion.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Solution API | `Content.Shared/Chemistry/EntitySystems/SharedSolutionContainerSystem.cs` |
| Reaction proto | `Content.Shared/Chemistry/Reaction/ReactionPrototype.cs` |
| Fish analyzer reagents | `Content.Server/_Fish/HealthAnalyzer/HealthAnalyzerSystem.Reagents.cs` |
| Fish medication UI | `Content.Client/_Fish/HealthAnalyzer/UI/FishHealthAnalyzerControl.Medication.cs` |
| Gas reactions | `GasReactionPrototype` — `ss14-atmos-system` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Chemistry/EntitySystems/SharedSolutionContainerSystem.cs` | TryAdd / transfer / mix |
| `Content.Shared/Chemistry/Components/SolutionComponent.cs` | Solution entity |
| `Content.Shared/Chemistry/Components/SolutionManager/SolutionManagerComponent.cs` | Manager |
| `Content.Shared/Chemistry/Components/Solution.cs` | Solution data |
| `Content.Shared/Chemistry/Reaction/ReactionPrototype.cs` | Beaker reactions |
| `Content.Server/_Fish/HealthAnalyzer/HealthAnalyzerSystem.Reagents.cs` | Fish analyzer reagents |
| `Content.Client/_Fish/HealthAnalyzer/UI/FishHealthAnalyzerControl.Medication.cs` | Medication pane |
| `Content.Shared/Fluids/SharedPuddleSystem.cs` | Overflow → puddle |
| Guide/chem JSON under `Content.Server/Chemistry` / guide generator | Chem guide data |

## Public API

Selected methods from `SharedSolutionContainerSystem`:

```csharp
public bool ResolveSolution(/* entity + name → SolutionComponent */)
public bool TryGetSolution(/* entity / EntProtoId / EntityPrototype overloads */)
public IEnumerable<(string? Name, Entity<SolutionComponent> Solution)> EnumerateSolutions(/* ... */)
public FixedPoint2 GetTotalPrototypeQuantity(Entity<SolutionManagerComponent?> owner, string reagentId)
public void UpdateChemicals(Entity<SolutionComponent> solution, bool needsReactionsProcessing = true, ReactionMixerComponent? mixerComponent = null)
public EntityUid GetSolutionOwner(Entity<SolutionComponent> entity)
public Solution SplitSolution / SplitStackSolution / SplitSolutionWithout
public void RemoveAllSolution(Entity<SolutionComponent> soln)
public void SetCapacity / SetCanReact
public bool TryAddReagent(/* ReagentQuantity / prototype+FixedPoint2 / ReagentId overloads; optional temperature */)
public FixedPoint2 RemoveReagent(/* overloads */)
public bool TryTransferSolution(Entity<SolutionComponent> soln, Solution source, FixedPoint2 quantity)
public bool TryAddSolution / FixedPoint2 AddSolution / bool ForceAddSolution
public bool TryMixAndOverflow(Entity<SolutionComponent> soln, Solution toAdd, FixedPoint2 overflowThreshold, out Solution overflowingSolution)
public void SetTemperature(Entity<SolutionComponent> soln, float temperature)
```

`DefaultSolution` EntProtoId = `"Solution"`. Quantities are `FixedPoint2`, not `float`. `ReactionPrototype.Reactants` is `Dictionary<ProtoId<ReagentPrototype>, ReactantInfo>`; `MinimumTemperature` maps from YAML `minTemp` (default `0`); `ConserveEnergy` defaults true.

## Fish-specific notes

Fish health analyzer reagent reads live in `HealthAnalyzerSystem.Reagents.cs` with client `FishHealthAnalyzerControl.Medication.cs`. A new reagent that should show on the scanner must be visible to that partial. Syndicate PAI hypo injects use chemistry solutions via `ss14-pai`.

## MUST

1. Add/transfer reagents through `TryAddReagent` / `TryTransferSolution` / `TryMixAndOverflow`.
2. Use `FixedPoint2` for volumes.
3. Spill overflow into puddles (`ss14-fluids`) — do not delete overflow solutions.

## MUST NOT

1. Storing moles as raw `float` on a new beaker component when the rest uses `FixedPoint2`.
2. Putting beaker recipes on `GasReactionPrototype`.
3. Using `IRobustRandom` to pick reaction products in shared predicted code.

## Related skills

- `ss14-medical` — analyzer / healing
- `ss14-fluids` — puddle overflow
- `ss14-body` — metabolizer organs
- `ss14-status-effects` — chem status effects
- `ss14-atmos-system` — gas reactions ≠ chem
- `ss14-pai` — syndicate hypo reagents
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent solution APIs

## Antipatterns

- Adding reagents with `float` math and a custom dictionary.
- A reaction with empty `Reactants` that never runs but still loads.
- Confusing `minTemp` with atmos fire / hotspot temperature.
- Using obsolete `PopupClient` for “beaker full”; prefer `PopupEntity`.
