---
name: ss14-access
description: "AccessReaderSystem.IsAllowed and door checks. Use when a lock, airlock, or console access list changes."
type: knowledge
lifecycle: active
---

# Access

`AccessReaderSystem` is the shared access check. Doors, APCs, and consoles call it. Station record keys are a second authorization path. Criminal-record status strings are not access tags (`ss14-criminal-records`).

## Timeless rules

1. **Gate locks/consoles with `IsAllowed` (or tag/key helpers)**, not job-id string compares in the door system. Jobs grant tags; the reader lists tags.
2. **Search inventory** via `FindAccessItemsInventory` / `FindAccessTags` — do not require the ID only in the active hand.
3. **Mutate reader lists** through TryAdd / TrySet / TryRemove helpers so logging and networked state stay consistent. Disable with `SetActive`, not a custom bool.
4. **Bolts are not access.** Emag paths go through `EmagSystem` + the reader, not copy-pasted APC logic.
5. **Criminal-record status is not an access tag.** Wire-module examine text is not an access level.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| IsAllowed + tag/key helpers | `Content.Shared/Access/Systems/AccessReaderSystem.cs` |
| Reader components | `Content.Shared/Access/` — `AccessReaderComponent` |
| Door use of access | `Content.Server/Doors/Systems/DoorSystem.cs` — `HasAccess` / `IsAllowed` |
| Bolts ≠ access | `Content.Shared/Doors/Systems/SharedDoorSystem.Bolts.cs` |
| Fish CC/ERT console access | `Resources/Prototypes/_Fish/Entities/Structures/Machines/Computers/cc_obr_console_access.yml` |
| Prison cell doors | `PrisonCellDoorSystem` under `Content.Server/_Sunrise/CriminalRecords/` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Access/Systems/AccessReaderSystem.cs` | IsAllowed + tag/key mutation |
| Access components under `Content.Shared/Access/` | `AccessReaderComponent`, levels |
| `Content.Server/Doors/Systems/DoorSystem.cs` | Door access use |
| `Content.Shared/Doors/Systems/SharedDoorSystem.Bolts.cs` | Bolts ≠ access |
| `Resources/Prototypes/_Fish/Entities/Structures/Machines/Computers/cc_obr_console_access.yml` | Fish CC/ERT console access |

## Public API

```csharp
public bool IsAllowed(EntityUid user, EntityUid target, AccessReaderComponent? reader = null)
public bool IsAllowed(/* tag/key overload with reader */)
public bool GetMainAccessReader(EntityUid uid, out Entity<AccessReaderComponent>? ent)
public bool AreAccessTagsAllowed(ICollection<ProtoId<AccessLevelPrototype>> accessTags, AccessReaderComponent reader)
public bool IsAccessAllowedByExtendedAccess(ICollection<ProtoId<AccessLevelPrototype>> access, AccessReaderComponent reader)
public bool AreStationRecordKeysAllowed(ICollection<StationRecordKey> keys, AccessReaderComponent reader)
public HashSet<EntityUid> FindPotentialAccessItems(EntityUid uid)
public ICollection<ProtoId<AccessLevelPrototype>> FindAccessTags(EntityUid uid, HashSet<EntityUid>? items = null)
public bool FindStationRecordKeys(EntityUid uid, out ICollection<StationRecordKey> recordKeys, HashSet<EntityUid>? items = null)
public bool FindAccessItemsInventory(EntityUid uid, out HashSet<EntityUid> items)
public void TryClearAccesses / TrySetAccesses / TryAddAccesses / TryAddAccess / TryRemoveAccesses / TryRemoveAccess
public void ClearAccessKeys / SetAccessKeys / AddAccessKey / RemoveAccessKey
public void ClearDenyTags / SetDenyTags / AddDenyTag / RemoveDenyTag
public void SetActive(Entity<AccessReaderComponent> ent, bool enabled)
public void SetLoggingActive(Entity<AccessReaderComponent> ent, bool enabled)
public void LogAccess(/* overloads */)
public void UpdateAccess(Entity<AccessReaderComponent> ent, string currentLevel)
```

Tags are `AccessLevelPrototype` ids. Re-confirm signatures with `rg "public bool IsAllowed" Content.Shared/Access/Systems/AccessReaderSystem.cs` before inventing overloads.

## Fish-specific notes

Fish central-command / ERT console access prototypes live in `cc_obr_console_access.yml`. Change the access prototype, then confirm `IsAllowed` reads that reader. `PrisonCellDoorSystem` still needs a reader. `FishIpcModuleWireInterface` examine text is not an access level (`ss14-ipc-borg-modules`, `ss14-wires`).

## MUST

1. Gate locks/consoles with `IsAllowed` (or tag/key helpers), not job-id string compares in the door system.
2. Search inventory via `FindAccessItemsInventory` / `FindAccessTags` instead of “ID in active hand only” hacks.
3. Mutate reader lists through TryAdd/TrySet/TryRemove helpers so logging/state stay consistent.

## MUST NOT

1. Treating criminal-record status as an access tag.
2. Copy-pasting APC emag logic into every console instead of calling `EmagSystem` + `IsAllowed`.
3. Using wire-module examine text as an access change.

## Related skills


- `ss14-doors` — DoorSystem and bolts
- `ss14-wires` — SharedWiresSystem, IPC wire module
- `ss14-criminal-records` — sentence math, corplaw.yml
- `ss14-verbs` — BUI, XAML, EUI
- `ss14-obr-nadzor` — CC console access
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent access APIs

## Antipatterns

- Comparing the player's job prototype to a string inside the door system. Jobs grant tags; the reader lists tags.
- Granting access by putting an ID in the hand and skipping `FindAccessItemsInventory`.
- Disabling the reader with a custom bool instead of `SetActive`.
