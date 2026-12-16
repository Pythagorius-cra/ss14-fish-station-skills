---
name: ss14-nutrition
description: "IngestionSystem, SatiationSystem (Hunger/Thirst types), edible solutions, and utensils. Use when eating, drinking, hunger, or thirst changes."
type: knowledge
lifecycle: active
---

# Nutrition / ingestion

Eating and drinking go through `IngestionSystem` (`TryIngest` / `CanConsume`). Hunger and thirst are **satiation types** on `SatiationComponent` (`SatiationSystem.Hunger` / `.Thirst`) — there is no separate `HungerSystem` / `ThirstSystem` on current master.

## Timeless rules

1. Start eat/drink with `TryIngest` / `CanIngest` / `CanConsume` — not by deleting food and inventing nutrition numbers.
2. Change hunger/thirst via `SatiationSystem` (`ModifyValue`, `SetValue`, `GetValueOrNull`) using `SatiationSystem.Hunger` / `Thirst` proto ids — do not invent parallel meters.
3. Mouth availability / blockers use `HasMouthAvailable` and ingestion blocker comps — honor cancel popups.
4. Solution volume uses `EdibleVolume` / `IsEmpty` / `CanAccessSolution`; trash via `SpawnTrash` / `AddTrash`.
5. Prefer `PopupEntity` for empty food, wrong utensil, mask blockers (see `IngestionSystem.API` / utensils).
6. Sunrise `SatiationMoodSystem` is a mood bridge — not a second hunger system.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Ingest API | `Content.Shared/Nutrition/EntitySystems/IngestionSystem.API.cs` — `TryIngest`, `CanConsume` |
| Core ingest | `IngestionSystem.cs`, `.Blockers.cs`, `.Utensils.cs` |
| Satiation | `SatiationSystem.cs`, `SatiationSystem.Proxy.cs` — `ModifyValue`, `SetValue` |
| Type ids | `SatiationSystem.Hunger`, `SatiationSystem.Thirst` |
| Components | `EdibleComponent`, `SatiationComponent`, `UtensilComponent`, `IngestionBlockerComponent` |
| Food sequence / pie | `FoodSequenceSystem.cs`, `SharedCreamPieSystem.cs` |
| Server extras | `Content.Server/Nutrition/EntitySystems/` (smoking, fat extractor, animal husbandry) |
| Sunrise mood | `Content.Server/_Sunrise/Nutrition/SatiationMoodSystem.cs` |
| Cue | `rg TryIngest\|ModifyValue Content.Shared/Nutrition` |

## Source of truth

| Path | Role |
| --- | --- |
| `IngestionSystem.API.cs` | Public ingest / nutrition / hydration helpers |
| `IngestionSystem.cs` | Digestibility / appearance |
| `SatiationSystem.cs` / `.Proxy.cs` | Hunger/thirst-like meters |
| `SatiationGrantSystem.cs` / `SatiationDamageSystem.cs` | Grant + starvation damage |
| `EdibleComponent.cs` / `SatiationComponent.cs` | Food + satiation data |
| `OpenableSystem.cs` / `PressurizedSolutionSystem.cs` | Open / spray drinks |
| `UtensilSystem.cs` | Required utensils |
| `SatiationTypePrototype` / `SatiationPrototype` | Threshold / rate prototypes |

## Public API (shape — re-read signatures)

```csharp
// IngestionSystem
public bool TryIngest(EntityUid user, EntityUid ingested)
public bool TryIngest(EntityUid user, EntityUid target, EntityUid ingested)
public bool CanConsume(EntityUid user, EntityUid target, EntityUid ingested)
public bool HasMouthAvailable(EntityUid user, EntityUid target, SlotFlags flags)
public FixedPoint2 EdibleVolume(Entity<EdibleComponent> entity)
public void SpawnTrash(Entity<EdibleComponent> entity, EntityUid? user = null)

// SatiationSystem
public static readonly ProtoId<SatiationTypePrototype> Hunger = "Hunger";
public static readonly ProtoId<SatiationTypePrototype> Thirst = "Thirst";
public float? GetValueOrNull(Entity<SatiationComponent> entity, ProtoId<SatiationTypePrototype> type)
public void SetValue(Entity<SatiationComponent> entity, ProtoId<SatiationTypePrototype> type, float value)
public void ModifyValue(/* entity, type, delta — re-read Proxy partial */)
```

## Procedures

1. **Eat/drink** — `CanConsume` then `TryIngest`; let solution transfer + satiation grants run.
2. **Adjust hunger** — `ModifyValue` / `SetValue` with `SatiationSystem.Hunger` (same for thirst).
3. **Blocked mouth** — respect `HasMouthAvailable` fail popups; do not force ingest.
4. **Empty / utensil** — check `IsEmpty` and utensil requirements before inventing new verbs.
5. **Fail feedback** — `PopupEntity`.

## MUST

1. Ingest through `TryIngest` / `CanConsume`.
2. Mutate hunger/thirst through `SatiationSystem` type ids.
3. Prefer `PopupEntity` for player-facing ingest fails.

## MUST NOT

1. Reintroducing standalone `HungerSystem` / `ThirstSystem` APIs that are not on master.
2. Deleting edible entities without `SpawnTrash` when the edible defines trash.
3. Client-authoritative satiation writes.

## Related skills


- `ss14-chemistry` — edible solutions / reagents
- `ss14-body` — stomach / digestion
- `ss14-fluids` — messy drink spills
- `ss14-species` — mouth / diet differences
- `ss14-alerts` — satiation alerts
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent hunger APIs

## Antipatterns

- Hardcoding nutrition floats instead of reading edible solution + satiation grant effects.
- Treating cream-pie / food-sequence as the general ingest path.
