---
name: ss14-botany
description: "Plant trays, PlantHolder lifecycle, harvest, mutation, and seed packets. Use when hydroponics, plant growth, or botany tools change."
type: knowledge
lifecycle: active
---

# Botany / hydroponics

Plants are entities with `PlantComponent` / `PlantHolderComponent` living in a `PlantTrayComponent`. Growth, harvest, mutation, chemicals, and gas exchange are separate systems under `Content.Shared/Botany` — do not shove all of that into one “BotanySystem” edit.

## Timeless rules

1. Mutate tray/plant state through `PlantTraySystem` / `PlantSystem` / `PlantHolderSystem` adjust helpers — not by writing `Health` / `Nutrient` fields from random systems.
2. Harvest via `PlantHarvestSystem.TryHandleHarvest` / `DoHarvest` — do not spawn produce by hand without the harvest path.
3. Seeds and snapshots go through `BotanySystem` (`SpawnSeedPacket`, `ClonePlantSnapshotData`, `TryRevertPlantToSeed`) — not ad-hoc prototype swaps.
4. Mutations use `MutationSystem` (`CheckRandomMutations`, `CrossMutations`, `SpeciesChange`) with `RandomPlantMutationListPrototype` tables.
5. Prefer `PopupEntity` for hoe/shovel/sample fails (see `BotanyHoeSystem`, `BotanyShovelSystem`).
6. Plant atmospheric consume/exude is botany gas exchange — not a reason to rewrite `AtmosphereSystem` (`ss14-atmos-system`).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Plant / tray API | `Content.Shared/Botany/Systems/PlantSystem.cs`, `PlantTraySystem.cs`, `PlantHolderSystem.cs` |
| Harvest | `PlantHarvestSystem.cs` — `TryHandleHarvest`, `DoHarvest` |
| Seeds / snapshots | `BotanySystem.Seed.cs` — `SpawnSeedPacket`, `ClonePlantSnapshotData` |
| Produce spawn | `BotanySystem.Produce.cs` — `SpawnProduce` |
| Mutation | `MutationSystem.cs` |
| Tools | `Content.Shared/Botany/Items/Systems/Botany*System.cs` |
| Server atmos helpers | `Content.Server/Botany/Systems/PlantAtmosphericSystem.cs`, `PlantConsumeExudeGasSystem.cs` |
| Analyzer | `PlantAnalyzerSystem.cs` (server + shared PlantAnalyzer) |
| Fish hydro YAML | `rg PlantTray\|hydroponics Resources/Prototypes/_Fish/Hydroponics` |

## Source of truth

| Path | Role |
| --- | --- |
| `PlantTraySystem.cs` | Water / nutrient / weed / pest / plant-in-tray |
| `PlantSystem.cs` | `UpdatePlant`, adjust potency/yield, `PlantingPlant`, `RemovePlant` |
| `PlantHolderSystem.cs` / `PlantHolderComponent.cs` | Age, health, harvest-ready, mutation levels |
| `PlantHarvestSystem.cs` | Harvest interact path |
| `BotanySystem.Seed.cs` / `.Produce.cs` | Seed packets + produce |
| `MutationSystem.cs` | Cross / random mutations |
| `PlantChemicalsSystem.cs` / `PlantToxinsSystem.cs` / `PlantWeedPestSystem.cs` | Chem / toxin / pest siblings |
| `SharedPlantAtmosphericSystem.cs` | Gas exchange with trays |
| `Content.Shared/Botany/Items/` | Hoe, shovel, swab, sample taker, seed item |

## Public API (shape — re-read signatures)

```csharp
// PlantTraySystem
public void PlantingPlantInTray(Entity<PlantTrayComponent?> trayEnt, EntityUid plantUid, float? healthOverride = null)
public void AdjustNutrient(Entity<PlantTrayComponent?> ent, float amount)
public void AdjustWater(Entity<PlantTrayComponent?> ent, float amount)
public bool TryGetAlivePlant(Entity<PlantTrayComponent?> ent, out EntityUid? plant)

// PlantHarvestSystem
public bool TryHandleHarvest(EntityUid plant, EntityUid user)
public void DoHarvest(Entity<PlantHolderComponent?> ent, EntityUid user)

// BotanySystem
public EntityUid SpawnSeedPacket(/* … */)
public bool TryRevertPlantToSeed(Entity<PlantComponent?, PlantDataComponent?> ent)
public void SpawnProduce(/* … */)
```

## Procedures

1. **Plant seed** — create/apply plant entity, then `PlantingPlantInTray` (or seed-item systems that already do this).
2. **Water / fertilize** — `AdjustWater` / `AdjustNutrient` (or reagent update path `UpdateReagents`).
3. **Harvest** — `TryHandleHarvest` → `DoHarvest`; produce via `SpawnProduce`.
4. **Mutate** — raise mutation level / call `CheckRandomMutations` or swab cross via `CrossMutations`.
5. **Fail feedback** — `PopupEntity` on tool/analyzer fails.

## MUST

1. Change tray/plant stats through botany adjust APIs.
2. Harvest through `PlantHarvestSystem`.
3. Prefer `PopupEntity` for player-facing botany fails.

## MUST NOT

1. Spawning produce without the harvest/produce path.
2. Editing atmos moles to “feed” plants instead of tray nutrient/water APIs.
3. Inventing a second mutation table format — use `RandomPlantMutationListPrototype`.

## Related skills

- `ss14-chemistry` — plant reagents / solutions
- `ss14-atmos-system` — tray gas exchange ≠ station atmos rewrite
- `ss14-fluids` — spills from botany chemicals
- `ss14-yaml-prototypes` — plant / mutation prototypes
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent botany APIs

## Antipatterns

- Writing `ReadyForHarvest = true` without going through growth/harvest systems.
- Treating `PlantHolderComponent` as the tray (tray is `PlantTrayComponent`; holder is plant lifecycle data).
