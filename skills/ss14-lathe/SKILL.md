---
name: ss14-lathe
description: "SharedLatheSystem.CanProduce and recipe packs, and the link to research databases. Use when a lathe recipe or tech unlock changes."
type: knowledge
lifecycle: active
---

# Lathes

`Content.Shared/Lathe/SharedLatheSystem.cs`:

```csharp
public void AddRecipesFromPacks(HashSet<ProtoId<LatheRecipePrototype>> recipes, IEnumerable<ProtoId<LatheRecipePackPrototype>> packs)
public bool CanProduce(EntityUid uid, string recipe, int amount = 1, LatheComponent? component = null)
public bool CanProduce(EntityUid uid, LatheRecipePrototype recipe, int amount = 1, LatheComponent? component = null)
public bool TryGetRecipesFromEntity(string prototype, [NotNullWhen(true)] out List<LatheRecipePrototype>? recipes)
```

`TechnologyDatabaseComponent` is `[Access(typeof(SharedResearchSystem), typeof(SharedLatheSystem))]`. Research calls `SharedResearchSystem.AddLatheRecipe` to put a recipe on that database. `CanProduce` is the lathe check. A pack that is not on the machine and not unlocked will fail `CanProduce`.

Materials come from `Content.Shared/Materials/SharedMaterialStorageSystem.cs` and `Content.Server/Materials/MaterialStorageSystem.cs`. Recipes spend those materials. Stacks are `Content.Shared/Stacks/SharedStackSystem.cs`. Do not decrement a stack by hand if the lathe already draws from material storage.

Fish mining redemption was PR #336 and is not merged. Do not add ore points in the lathe system as if that PR landed.

## Related skills

- `ss14-research` — TechnologyDatabaseComponent
- `ss14-stacks` — SharedStackSystem
- `ss14-construction` — constructionGraph, flatpacks
- `ss14-cargo` — funds, bounties, telepad

## Antipatterns

- Spawning the recipe entity with `SpawnEntity` and skipping material cost.
- Unlocking a tech by calling `CanProduce` only. Availability is `SharedResearchSystem.IsTechnologyAvailable`.
- `amount` less than 1. The parameter defaults to 1. Pass the queue count explicitly.
