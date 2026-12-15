---
name: ss14-stacks
description: "SharedStackSystem and material storage, as lathes and construction steps consume them. Use when a sheet, stack count, or material change happens."
type: knowledge
lifecycle: active
---

# Stacks and materials

`Content.Shared/Stacks/SharedStackSystem.cs` and `SharedStackSystem.API.cs` split and merge stacks. Server logic is `Content.Server/Stack/StackSystem.cs`. Materials on machines are `Content.Server/Materials/MaterialStorageSystem.cs` and `Content.Shared/Materials/SharedMaterialStorageSystem.cs`.

Construction steps consume materials by id. The cable cuff graph uses `material: Cable` and `amount: 15`. That amount is the construction step, not `SharedStackSystem` count on a specific entity, until the step runs and the construction system takes the material.

Lathe production spends material storage after `CanProduce` succeeds. Do not also decrement a stack in the player's hand for the same recipe.

`FloorTransparent` drops `SheetGlass1` when pried (`itemDrop` on the tile). That spawn is the tile definition, not a stack merge. If you change the drop, keep it a stack prototype that `SharedStackSystem` understands.

## Related skills

- `ss14-storage` — storage insert vs hands / modules
- `ss14-lathe` — SharedLatheSystem.CanProduce
- `ss14-construction` — constructionGraph, flatpacks

## Antipatterns

- Setting `StackComponent` count above the max by assignment. Use the stack API so the visual and the split behavior stay in sync.
- Using `float` sheet counts. Construction `amount` is an integer. Solutions use `FixedPoint2`. Stacks are counts.
- Deleting the stack entity at count 0 from shared predicted code with `Del`. Follow the stack system's own zero path.
