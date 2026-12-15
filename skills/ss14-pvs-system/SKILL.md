---
name: ss14-pvs-system
description: "PVS on the RobustToolbox commit Fish Station pins: chunks, ExpandPvsEvent, and PvsOverrideSystem force-send. Use when an entity is invisible to a client that should see it, or visible when it should not."
type: knowledge
lifecycle: active
---

# PVS

PVS is the server filter that decides which entities a session receives. Implementation is in RobustToolbox (submodule pin), not `Content.*`. Content code should prefer normal transforms; use force-send overrides sparingly.

## Source of truth

| Path | Role |
| --- | --- |
| `Robust.Server/GameStates/PvsSystem.cs` | Core PVS (`internal sealed partial`) |
| `PvsSystem.Chunks.cs` / `.Overrides.cs` / `.Leave.cs` / `.Send.cs` / `.ToSendSet.cs` | Partials |
| `PvsChunk.cs` | Chunk data |
| `PvsOverrideSystem.cs` | Force-send / session overrides |
| Fish `.gitmodules` Robust commit | Pin for API truth |
| Content consumers (e.g. cuff `Filter.Pvs`) | Recipient filters ≠ overrides |

At the commit recorded for this skill (`36905986f6809420dbc78168fc494f91723d356b` in `.gitmodules`), types above apply. Re-read the pin before inventing new PVS APIs.

## Public API

`PvsSystem.ChunkSize` equals `ChunkEntitySystem.ChunkSize` — do not hardcode `8`; use `PvsSystem.ChunkSize`. `PvsSystem.DirtyBufferSize` is `20`. `GetChunkIndices` divides coordinates by chunk size and floors.

`ExpandPvsEvent(ICommonSession session, int mask)` — mask also affects global/session overrides from `PvsOverrideSystem` for that expand. Subscribe for temporary extra entities; do not convert temporary expands into permanent overrides.

`PvsOverrideSystem` sets: `GlobalOverride`, `ForceSend`, `SessionOverrides`, `SessionForceSend`.

```csharp
public void AddForceSend(EntityUid uid)
public void RemoveForceSend(EntityUid uid)
public void AddForceSend(EntityUid uid, ICommonSession session)
public void RemoveForceSend(EntityUid uid, ICommonSession session)
```

Debug command: `pvs_override_info`. Maps/grids hook `MapCreatedEvent` / `MapRemovedEvent` / `GridInitializeEvent` / `GridRemovalEvent`. Deleting an entity removes it from override sets.

## Fish-specific notes

ObrNadzor does **not** use `AddForceSend` for the eye — it moves the operator eye with mover relay (`SetEye` / `RemoveRelay`). The operator sees what the eye's PVS sees. Forcing the whole station into one session defeats PVS and is not what that PR did (`ss14-obr-nadzor`). `Filter.Pvs(target, entityManager: EntityManager)` (e.g. cuff uncuff popups) is a recipient set, not an override registration. Performance Guardian nearby-player range is `pg.nearby_player_range` on `FishCCVars` — related to diagnosis, not a PVS API.

## MUST

1. Prefer normal parent/transform so nearby grid entities enter PVS naturally.
2. Use `AddForceSend` only for entities that must arrive when far; `RemoveForceSend` when the UI/session ends.
3. Re-read the Robust pin before documenting numeric chunk sizes or new methods.

## MUST NOT

1. Calling `AddForceSend` on every mob on an expedition map.
2. Leaving session force-send after `EndSession`.
3. Copying `PvsSystem` into `Content.Server/_Fish` — partials are `internal` to the engine assembly.

## Related skills

- `ss14-netcode-system` — `Dirty` / networked fields
- `ss14-obr-nadzor` — eye relay vs force-send
- `ss14-surveillance` — camera viewers
- `ss14-prediction-system` — client visibility limits
- `ss14-cvars-system` — `pg.*` vs networking
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent PVS APIs

## Antipatterns

- Assuming the client can query an entity that left PVS (local copy deleted).
- Using force-send as a substitute for parenting an eye correctly.
- Hardcoding chunk size `8` in content code.
