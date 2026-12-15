---
name: ss14-pvs-system
description: "PVS on the RobustToolbox commit Fish Station pins: chunks, ExpandPvsEvent, and PvsOverrideSystem force-send. Use when an entity is invisible to a client that should see it, or visible when it should not."
type: knowledge
lifecycle: active
---

# PVS

PVS is the server filter that decides which entities a session receives. The implementation is in RobustToolbox, not in `Content.*`. Fish Station pins the submodule. At the commit checked for this skill (`36905986f6809420dbc78168fc494f91723d356b` in `.gitmodules`), the types are:

- `Robust.Server/GameStates/PvsSystem.cs`, `internal sealed partial class PvsSystem`
- `PvsSystem.Chunks.cs`, `PvsSystem.Overrides.cs`, `PvsSystem.Leave.cs`, `PvsSystem.Send.cs`, `PvsSystem.ToSendSet.cs`, and the other `PvsSystem.*.cs` partials next to them
- `PvsChunk.cs`
- `PvsOverrideSystem.cs`

`PvsSystem.ChunkSize` is `ChunkEntitySystem.ChunkSize`. `GetChunkIndices` divides coordinates by that size and floors them. This skill does not record a numeric chunk size because the constant lives on `ChunkEntitySystem`, which was not re-read here. Do not hardcode `8` in new code. Use `PvsSystem.ChunkSize`.

`PvsSystem.DirtyBufferSize` is `20`.

## ExpandPvsEvent

`PvsSystem.cs` defines `ExpandPvsEvent(ICommonSession session, int mask)`. The comment on the mask says it also affects global and session overrides from `PvsOverrideSystem` for that expand. Subscribe if a station-wide event must pull extra entities into one session for one send. Do not add those entities to a permanent override if the expand is temporary.

## Overrides

`PvsOverrideSystem` keeps:

- `GlobalOverride`
- `ForceSend`
- `SessionOverrides`
- `SessionForceSend`

Public methods on that type:

```csharp
public void AddForceSend(EntityUid uid)
public void RemoveForceSend(EntityUid uid)
public void AddForceSend(EntityUid uid, ICommonSession session)
public void RemoveForceSend(EntityUid uid, ICommonSession session)
```

The debug command registered in `Initialize` is `pvs_override_info`.

Maps and grids are hooked: `MapCreatedEvent`, `MapRemovedEvent`, `GridInitializeEvent`, `GridRemovalEvent`. Deleting an entity removes it from the override sets.

ObrNadzor does not use `AddForceSend` for the eye. It moves the operator's eye with the mover relay (`SetEye` / `RemoveRelay` in the observe partial). The operator sees what the eye's PVS sees. Forcing the whole station into one session would defeat PVS and is not what that PR did.

## What content should do

- Prefer a normal parent and a normal transform. An entity on a grid near the player is in PVS without an override.
- Use `AddForceSend` for an entity that must arrive even when it is far, such as a singleton the client UI is already subscribed to. Remove it when the UI closes.
- `Filter.Pvs(target, entityManager: EntityManager)` is how `SharedCuffableSystem` picks bystanders for the uncuff popup. That filter is the recipient set, not a way to register an override.

## Related skills

- `ss14-netcode-system` — AutoNetworkedField, Dirty
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-surveillance` — SurveillanceCameraSystem vs nadzor eye
- `ss14-prediction-system` — IGameTiming, obsolete popups, predicted side effects

## Antipatterns

- Calling `AddForceSend` on every mob on an expedition map. `ExpeditionMobSystem` only scales HTN vision radii.
- Leaving a session force-send in place after `EndSession`.
- Assuming the client can query an entity that left PVS. The client deletes its local copy. A do-after on that entity is the server's.
- Copying `PvsSystem` into `Content.Server/_Fish`. The partials are `internal` to the engine assembly.
