---
name: ss14-lathe
description: "SharedLatheSystem.CanProduce and recipe packs, and the link to research databases. Use when a lathe recipe or tech unlock changes."
type: knowledge
lifecycle: active
---

# Lathes

Shared checks live on `SharedLatheSystem`. Server production/queue is `LatheSystem` (+ `LatheProducingSystem`). Research unlocks recipes onto `TechnologyDatabaseComponent` via `SharedResearchSystem.AddLatheRecipe`; the lathe then gates with `CanProduce`.

## Timeless rules

1. Gate production with `CanProduce` after research unlock / pack membership.
2. Queue via `TryAddToQueue` / `TryStartProducing`; finish/abort through server APIs.
3. Spend materials through material storage systems — not hand-decrement beside the lathe.
4. Availability for research is `IsTechnologyAvailable` — `CanProduce` alone is not an unlock.
5. Prefer `PopupEntity` for missing-materials fails.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| CanProduce / packs | `Content.Shared/Lathe/SharedLatheSystem.cs` |
| Lathe data / BUI messages | `LatheComponent.cs`, `LatheMessages.cs` |
| Packs / recipes | `LatheRecipePackPrototype.cs`, `Content.Shared/Research/Prototypes/LatheRecipePrototype.cs` |
| Server queue / produce | `Content.Server/Lathe/LatheSystem.cs`, `LatheProducingSystem.cs` |
| Materials | `SharedMaterialStorageSystem`, server `MaterialStorageSystem` |
| Research grant | `SharedResearchSystem.AddLatheRecipe` (`ss14-research`) |
| Closed mining-redemption claims | Do not invent ore-points-in-lathe without a merged path — re-check PRs before citing |

`MaxItemsPerRequest` and `InverseRecipes` live on the shared system — re-read constants if changed.

## Source of truth

| Path | Role |
| --- | --- |
| `SharedLatheSystem.cs` | `CanProduce`, packs, recipe name/desc helpers |
| `LatheSystem.cs` | Queue / start / finish / abort |
| `LatheProducingSystem.cs` | In-progress production |
| Material storage systems | Recipe material spend |
| `AddLatheRecipe` | Research → database unlock |

## Public API (shape — re-read signatures)

```csharp
public bool CanProduce(EntityUid uid, LatheRecipePrototype recipe, int amount = 1, LatheComponent? component = null)
public bool CanProduce(EntityUid uid, string recipe, int amount = 1, LatheComponent? component = null)
public HashSet<ProtoId<LatheRecipePrototype>> GetAllPossibleRecipes(LatheComponent component)
public void AddRecipesFromPacks(/* ... */)
public bool TryAddToQueue(EntityUid uid, LatheRecipePrototype recipe, int quantity, LatheComponent? component = null)
public bool TryStartProducing(EntityUid uid, LatheComponent? component = null)
public void FinishProducing(/* ... */)
public void AbortProduction(EntityUid uid, LatheComponent? component = null)
```

## Procedures

1. **Unlock** — research calls `AddLatheRecipe`; confirm with `IsTechnologyAvailable` / unlocked state (`ss14-research`).
2. **Gate** — `CanProduce` checks pack membership + materials + amount before queueing.
3. **Produce** — `TryAddToQueue` → `TryStartProducing` → `FinishProducing`; abort with `AbortProduction` (clears producing comps).
4. **Materials** — spend through material storage / stacks (`ss14-stacks`) — never `Spawn` the result while skipping cost.
5. **UI** — missing-materials / queue fails use `PopupEntity`; BUI messages stay server-authoritative (`ss14-verbs`).

## MUST

1. `CanProduce` after unlock/pack membership.
2. Queue/start/finish/abort through lathe APIs.
3. Material spend through material storage.

## MUST NOT

1. Spawning the recipe entity with `Spawn` and skipping material cost.
2. Unlocking a tech by calling `CanProduce` only.
3. Leaving a producing component after abort without `AbortProduction`.

## Related skills


- `ss14-research` — `TechnologyDatabaseComponent`, `AddLatheRecipe`
- `ss14-stacks` — SharedStackSystem
- `ss14-construction` — graphs / flatpacks vs lathe
- `ss14-cargo` — lathe recipe pricing helpers
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — closed / invented lathe features

## Antipatterns

- Editing only the YAML pack and forgetting dynamic unlock packs on the database.
