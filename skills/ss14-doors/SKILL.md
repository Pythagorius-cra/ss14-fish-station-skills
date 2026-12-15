---
name: ss14-doors
description: "DoorSystem, bolts, and access checks. Use when an airlock, bolt, or prison door changes."
type: knowledge
lifecycle: active
---

# Doors

`Content.Server/Doors/Systems/DoorSystem.cs` and `Content.Shared/Doors/Systems/SharedDoorSystem.cs` are the door. Bolts are `SharedDoorSystem.Bolts.cs`. The client system is `Content.Client/Doors/DoorSystem.cs`.

Who may open a door is `AccessReaderSystem.IsAllowed`, not a job id on the door. Prison cells add `Content.Server/_Sunrise/CriminalRecords/Systems/PrisonCellDoorSystem.cs`. Cult doors add `Content.Server/_Sunrise/BloodCult/Structures/RunicDoorSystem.cs`. A Fish door should call the shared door system and put new rules in a partial under `_Fish` or `_Sunrise` matching the file you are extending.

`GridTileCollisionSystem` treats full-tile fixtures as dense blockers. A closed airlock is that kind of blocker. `FloorTransparent` does not block by itself. A door on a transparent tile still collides when its fixture is full-tile.

Bolting a door is not the same as cutting power. `ApcSystem` feeds the LV net. `ActivatableUIRequiresPowerSystem` is for UIs. Door power behavior stays on the door and the APC receiver.

## Related skills

- `ss14-access` — AccessReaderSystem.IsAllowed
- `ss14-wires` — SharedWiresSystem, IPC wire module
- `ss14-device-linking` — signals vs pipes and power
- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding

## Antipatterns

- Setting `PreventCollideEvent` on every door to imitate transparent tiles. Doors should keep colliding.
- Opening a bolted door from the access reader. Bolts are the bolt partial.
- Copying `RunicDoorSystem` into a station airlock.
