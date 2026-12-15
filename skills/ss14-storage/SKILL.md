---
name: ss14-storage
description: "SharedStorageSystem insert path and how it differs from hands, borg modules, and IPC module hosts. Use when a bag, implant case, or container whitelist changes."
type: knowledge
lifecycle: active
---

# Storage

Bags and storage containers use `SharedStorageSystem` insert/UI helpers. This is **not** hands, **not** borg module slots, and **not** `FishIpcModuleHost` (`ss14-ipc-borg-modules`). Implant storage uses implant systems that may wrap storage comps (`ss14-implants`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Storage/EntitySystems/SharedStorageSystem.cs` | Insert / UI / grid |
| Storage components under `Content.Shared/Storage/` | `StorageComponent` |
| Item size / grid helpers | Fit checks |
| Hands / virtual item systems | ≠ storage |

## Public API

```csharp
public void CopyComponent(Entity<StorageComponent?> source, EntityUid target)
public bool TryGetStorageLocation(Entity<ItemComponent?> itemEnt, out BaseContainer? container, out StorageComponent? storage, out ItemStorageLocation loc)
public void OpenStorageUI(EntityUid uid, EntityUid actor, StorageComponent? storageComp = null, bool silent = true)
public virtual void UpdateUI(Entity<StorageComponent?> entity)
public void UpdateAppearance(Entity<StorageComponent?, AppearanceComponent?> entity)
public void TransferEntities(EntityUid source, EntityUid target, EntityUid? user = null, /* ... */)
public bool CanInsert(/* ... */)
public bool InsertAt(/* ... */)
public bool Insert(/* overloads */)
public bool PlayerInsertHeldEntity(Entity<StorageComponent?> ent, Entity<HandsComponent?> player)
public bool PlayerInsertEntityInWorld(Entity<StorageComponent?> uid, EntityUid player, EntityUid toInsert, bool playSound = true)
public bool TrySetItemStorageLocation(/* ... */)
public bool TryGetAvailableGridSpace(/* ... */)
public bool FindSavedLocation(/* ... */)
public void SaveItemLocation(/* ... */)
public bool ItemFitsInGridLocation(/* overloads */)
```

## Fish-specific notes

IPC modules and borg modules have dedicated hosts — never “fix” module insert by stuffing entities into a bag storage. HandOffer and cuff flows use hands/do-after, not storage insert (`ss14-interaction-system`, `ss14-bugfix-patterns`).

## MUST

1. Insert via `CanInsert` / `Insert` / player insert helpers.
2. Open/update UI through `OpenStorageUI` / `UpdateUI`.
3. Transfer between storages with `TransferEntities`.

## MUST NOT

1. Using storage insert for borg/IPC modules.
2. Writing grid locations without `TrySetItemStorageLocation` / fit checks.
3. Client-only inserts as inventory authority.

## Related skills

- `ss14-clothing` — worn bags
- `ss14-stacks` — stacked inserts
- `ss14-implants` — storage implants
- `ss14-ipc-borg-modules` — module hosts ≠ storage
- `ss14-interaction-system` — hand offer
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — module vs bag myths

## Antipatterns

- Ignoring whitelist/size and force-parenting into the container.
- Using obsolete `PopupClient` on insert fail; prefer `PopupEntity`.
