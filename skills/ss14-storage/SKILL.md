---
name: ss14-storage
description: "SharedStorageSystem insert path and how it differs from hands, borg modules, and IPC module hosts. Use when a bag, implant case, or container whitelist changes."
type: knowledge
lifecycle: active
---

# Storage

Bags and storage containers use `SharedStorageSystem` insert/UI helpers. This is **not** hands, **not** borg module slots, and **not** `FishIpcModuleHost` (`ss14-ipc-borg-modules`). Implant storage may wrap storage comps (`ss14-implants`).

## Timeless rules

1. Insert through `CanInsert` then `Insert` / `InsertAt` / player helpers — honor whitelist, blacklist, max size, grid fit.
2. Open/update UI via `OpenStorageUI` / `UpdateUI`; appearance via `UpdateAppearance`.
3. Transfer between bags with `TransferEntities` — do not raw-parent entities into storage containers.
4. Never “fix” borg/IPC module install by stuffing entities into bag storage (`ss14-ipc-borg-modules`).
5. Prefer `PopupEntity` on insert fail (obsolete `PopupClient` forbidden).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Storage/EntitySystems/SharedStorageSystem.cs` | Insert / UI / grid / transfer |
| `Content.Shared/Storage/StorageComponent.cs` | `Grid`, `OccupiedGrid`, `MaxItemSize`, `Whitelist`, `Blacklist` |
| Item size prototypes | Fit checks via item size |
| Hands / virtual items | ≠ storage (`ss14-interaction-system`) |

Re-find: `rg public bool CanInsert\|Insert\( Content.Shared/Storage/EntitySystems/SharedStorageSystem.cs`.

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

## Procedures

1. **Insert** — `CanInsert` then `Insert` / `InsertAt` / player helpers; honor whitelist, blacklist, max size, grid fit.
2. **UI** — `OpenStorageUI` / `UpdateUI`; appearance via `UpdateAppearance`.
3. **Dump between bags** — `TransferEntities` (used by transfer verbs).
4. **Saved slots** — `SaveItemLocation` / `FindSavedLocation` / `TrySetItemStorageLocation` instead of raw grid writes.
5. **Modules** — never “fix” borg/IPC module install by stuffing entities into bag storage.

## MUST

1. Insert via `CanInsert` / `Insert` / player insert helpers.
2. Open/update UI through storage helpers.
3. Keep HandOffer / cuff flows on hands/do-after paths (`ss14-interaction-system`, `ss14-bugfix-patterns`).

## MUST NOT

1. Using storage insert for borg/IPC modules.
2. Writing grid locations without fit helpers.
3. Client-only inserts as inventory authority.
4. Ignoring whitelist/size and force-parenting into the container.

## How to re-verify

1. `rg "public bool (CanInsert|Insert)|OpenStorageUI|TransferEntities" Content.Shared/Storage/EntitySystems/SharedStorageSystem.cs`
2. Confirm `StorageComponent` still exposes `Whitelist`, `Blacklist`, `MaxItemSize`, `Grid`.
3. Grep callers that confuse storage with modules: IPC/borg inserts must stay on `ss14-ipc-borg-modules`.
4. Insert-fail popups: prefer `PopupEntity`.

## Related skills


- `ss14-clothing` — worn bags
- `ss14-stacks` — stacked inserts
- `ss14-implants` — storage implants
- `ss14-ipc-borg-modules` — module hosts ≠ storage
- `ss14-interaction-system` — hand offer
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — module vs bag myths

## Antipatterns

- Using obsolete `PopupClient` on insert fail; prefer `PopupEntity`.
- Treating container parenting alone as a successful storage insert (skips grid/whitelist).
