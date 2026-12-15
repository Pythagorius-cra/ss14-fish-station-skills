---
name: ss14-access
description: "AccessReaderSystem.IsAllowed and door checks. Use when a lock, airlock, or console access list changes."
type: knowledge
lifecycle: active
---

# Access

`Content.Shared/Access/Systems/AccessReaderSystem.cs` is the check. `ApcSystem` injects it before it toggles the breaker.

```csharp
public bool IsAllowed(EntityUid user, EntityUid target, AccessReaderComponent? reader = null)
public bool AreAccessTagsAllowed(ICollection<ProtoId<AccessLevelPrototype>> accessTags, AccessReaderComponent reader)
public bool GetMainAccessReader(EntityUid uid, [NotNullWhen(true)] out Entity<AccessReaderComponent>? ent)
```

Tags are `AccessLevelPrototype` ids. Station record keys are a second path: `AreStationRecordKeysAllowed` and `FindStationRecordKeys`. Do not treat a criminal-record status string as an access tag.

Doors use `Content.Server/Doors/Systems/DoorSystem.cs` and `Content.Shared/Doors/Systems/SharedDoorSystem.Bolts.cs`. Bolts are not access. An emag is `EmagSystem`, which `ApcSystem` already uses for the APC. A new console should call `IsAllowed` and, if it can be emagged, `EmagSystem`, instead of copying the APC method.

Fish central-command console access prototypes live in `Resources/Prototypes/_Fish/Entities/Structures/Machines/Computers/cc_obr_console_access.yml`. PR #349 restricted Central Command and ERT consoles. PR #348 added the consoles. Change the access prototype, then confirm `IsAllowed` reads that reader.

`PrisonCellDoorSystem` is the criminal-records door. It still needs a reader.

## Related skills

- `ss14-doors` — DoorSystem and bolts
- `ss14-wires` — SharedWiresSystem, IPC wire module
- `ss14-criminal-records` — sentence math, corplaw.yml
- `ss14-ui-hud` — BUI, XAML, EUI

## Antipatterns

- Comparing the player's job prototype to a string inside the door system. Jobs grant tags. The reader lists tags.
- Granting access by putting an ID in the hand and skipping `FindAccessItemsInventory`. The reader already searches the inventory.
- Using `FishIpcModuleWireInterface` examine text as an access change. That module reports whether a panel is open. It is not an access level.
