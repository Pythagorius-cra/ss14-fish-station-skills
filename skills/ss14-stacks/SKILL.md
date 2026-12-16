---
name: ss14-stacks
description: "SharedStackSystem and material storage, as lathes and construction steps consume them. Use when a sheet, stack count, or material change happens."
type: knowledge
lifecycle: active
---

# Stacks

Item/material stacks are `SharedStackSystem` (+ `.API`). Lathes and construction consume stacks through material storage / graph steps — do not hand-decrement beside those systems. Counts are networked; mutations must go through the API so `Dirty` happens correctly.

## Timeless rules

1. Change counts only via `SetCount` / `ReduceCount` / `TryUse` — never write `StackComponent` count fields by hand (misses Dirty/networking).
2. Split with `UserSplit` / `Split` / `GetOne`; merge with `TryMergeStacks` / `MergeStacks` / contact helpers.
3. Respect `GetMaxCount` / `GetAvailableSpace` before merges; do not merge different stack types.
4. Lathe / construction material spend goes through those systems — not a parallel stack counter (`ss14-lathe`, `ss14-construction`).
5. Prefer `PopupEntity` for cannot-split fails (obsolete `PopupClient` forbidden).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Stack root | `Content.Shared/Stacks/SharedStackSystem.cs` — `UserSplit`, `Split` |
| Count / merge API | `Content.Shared/Stacks/SharedStackSystem.API.cs` — `SetCount`, `TryUse`, `TryMergeStacks` |
| Components / protos | `Content.Shared/Stacks/` |
| Lathe materials | `SharedMaterialStorageSystem` (`ss14-lathe`) |
| Construction steps | graph `material:` consumption (`ss14-construction`) |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Stacks/SharedStackSystem.cs` | Stack system root |
| `Content.Shared/Stacks/SharedStackSystem.API.cs` | Public count/merge/split API |
| Stack components/prototypes under `Content.Shared/Stacks/` | `StackComponent`, stack protos |
| `Content.Shared/Materials/SharedMaterialStorageSystem.cs` | Lathe materials |
| Construction material steps | Graph consumption |

## Public API

```csharp
public EntityUid GetOne(Entity<StackComponent?> stackEnt)
public void MergeStacks(ref HashSet<EntityUid> stacks)
public HashSet<EntityUid> MergeStacksAtPosition(MapCoordinates pos, float range = 0.5f, LookupFlags flags = ...)
public bool TryMergeStacks(/* donor/target overloads */)
public void TryMergeToHands(Entity<StackComponent?> item, Entity<HandsComponent?> user)
public bool TryMergeToContacts(Entity<StackComponent?, TransformComponent?> donor)
public bool TryMergeToStacks(Entity<StackComponent?> donor, HashSet<Entity<StackComponent>> stacks)
public void SetCount(Entity<StackComponent?> ent, int amount)
public void SetCount(EntityUid uid, int amount, StackComponent? component = null)
public void ReduceCount(Entity<StackComponent?> ent, int amount)
public bool TryUse(Entity<StackComponent?> ent, int amount)
public int GetCount(Entity<StackComponent?> ent)
public int GetMaxCount(/* StackComponent / EntProtoId / EntityPrototype / EntityUid / StackPrototype / ProtoId overloads */)
public int GetAvailableSpace(StackComponent component)
```

Split helpers include `UserSplit` / `Split` on the stack system surface used by UI/interaction (see `SharedStackSystem` + API partial). Prefer `TryUse` when consuming a known amount.

## Fish-specific notes

No Fish-specific stack type replaces upstream. Lathe material spend and construction `material:` steps both ultimately reduce stacks — fix recipe cost in those systems, not by inventing a parallel stack counter. Cargo pricing may call into stack contents via `PricingSystem` (`ss14-cargo`).

## MUST

1. Split with `UserSplit` / `Split` / `GetOne`; merge with `TryMergeStacks` / `MergeStacks`.
2. Change counts via `SetCount` / `ReduceCount` / `TryUse`.
3. Respect `GetMaxCount` / `GetAvailableSpace` before merges.

## MUST NOT

1. Writing `StackComponent` count fields without the API (misses Dirty/networking).
2. Merging into a different stack type.
3. Client-only merges as authority for inventory.

## Related skills


- `ss14-storage` — bags vs stacks
- `ss14-lathe` — material consumption
- `ss14-construction` — material graph steps
- `ss14-cargo` — pricing stacked goods
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent stack APIs

## Antipatterns

- Ignoring `GetOne` when a recipe needs a single unit entity.
- Merging only on client prediction without server authority.
- Using obsolete `PopupClient` for “cannot split”; prefer `PopupEntity`.
