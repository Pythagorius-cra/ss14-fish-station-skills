---
name: ss14-lathe
description: "SharedLatheSystem.CanProduce and recipe packs, and the link to research databases. Use when a lathe recipe or tech unlock changes."
type: knowledge
lifecycle: active
---

# Lathes

Shared checks live on `SharedLatheSystem`. Server production/queue is `LatheSystem` (+ `LatheProducingSystem`). Research unlocks recipes onto `TechnologyDatabaseComponent` via `SharedResearchSystem.AddLatheRecipe`; the lathe then gates with `CanProduce`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Lathe/SharedLatheSystem.cs` | CanProduce / packs |
| `Content.Shared/Lathe/LatheComponent.cs` | Lathe data |
| `Content.Shared/Lathe/LatheMessages.cs` | BUI messages |
| `Content.Shared/Lathe/Prototypes/LatheRecipePackPrototype.cs` | Packs |
| `Content.Shared/Research/Prototypes/LatheRecipePrototype.cs` | Recipes |
| `Content.Server/Lathe/LatheSystem.cs` | Queue / produce |
| `Content.Server/Lathe/LatheProducingSystem.cs` | Producing tick |
| `Content.Server/Lathe/Components/LatheProducingComponent.cs` | Active produce |
| `Content.Shared/Materials/SharedMaterialStorageSystem.cs` | Materials |
| `Content.Server/Materials/MaterialStorageSystem.cs` | Server materials |

## Public API

From `SharedLatheSystem`:

```csharp
public HashSet<ProtoId<LatheRecipePrototype>> GetAllPossibleRecipes(LatheComponent component)
public void AddRecipesFromPacks(HashSet<ProtoId<LatheRecipePrototype>> recipes, IEnumerable<ProtoId<LatheRecipePackPrototype>> packs)
public bool CanProduce(EntityUid uid, string recipe, int amount = 1, LatheComponent? component = null)
public bool CanProduce(EntityUid uid, LatheRecipePrototype recipe, int amount = 1, LatheComponent? component = null)
public static int AdjustMaterial(int original, bool reduce, float multiplier)
public bool TryGetRecipesFromEntity(string prototype, out List<LatheRecipePrototype>? recipes)
public string GetRecipeName(/* ProtoId or prototype */)
public string GetRecipeDescription(/* ProtoId or prototype */)
```

`InverseRecipes` dictionary and `MaxItemsPerRequest = 10_000` are public on the shared system.

From `LatheSystem`:

```csharp
public bool TryGetAvailableRecipes(EntityUid uid, out List<ProtoId<LatheRecipePrototype>>? recipes, LatheComponent? component = null, bool getUnavailable = false)
public List<ProtoId<LatheRecipePrototype>> GetAvailableRecipes(EntityUid uid, LatheComponent component, bool getUnavailable = false)
public bool TryAddToQueue(EntityUid uid, LatheRecipePrototype recipe, int quantity, LatheComponent? component = null)
public bool TryStartProducing(EntityUid uid, LatheComponent? component = null)
public void FinishProducing(EntityUid uid, LatheComponent? comp = null, LatheProducingComponent? prodComp = null)
public void UpdateUserInterfaceState(EntityUid uid, LatheComponent? component = null)
public void AddRecipesFromDynamicPacks(ref LatheGetRecipesEvent args, TechnologyDatabaseComponent database, IEnumerable<ProtoId<LatheRecipePackPrototype>> packs)
public void AbortProduction(EntityUid uid, LatheComponent? component = null)
```

## Fish-specific notes

Fish mining redemption PR #336 is **not merged** — do not add ore points in the lathe system as if it landed. Material spend goes through material storage + stacks (`ss14-stacks`), not hand-decrementing stacks beside the lathe.

## MUST

1. Gate production with `CanProduce` after research `AddLatheRecipe` / pack membership.
2. Queue via `TryAddToQueue` / `TryStartProducing`; finish/abort through the server APIs.
3. Spend materials through material storage systems.

## MUST NOT

1. Spawning the recipe entity with `Spawn` and skipping material cost.
2. Unlocking a tech by calling `CanProduce` only — availability is `IsTechnologyAvailable`.
3. Passing `amount` less than 1 without intent (`amount` defaults to 1).

## Related skills

- `ss14-research` — `TechnologyDatabaseComponent`, `AddLatheRecipe`
- `ss14-stacks` — SharedStackSystem
- `ss14-construction` — graphs / flatpacks vs lathe
- `ss14-cargo` — `GetLatheRecipePrice`
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — closed PR #336

## Antipatterns

- Editing only the YAML pack and forgetting dynamic unlock packs on the database.
- Leaving a producing component after abort without `AbortProduction`.
- Using obsolete `PopupClient` for “missing materials”; prefer `PopupEntity`.
