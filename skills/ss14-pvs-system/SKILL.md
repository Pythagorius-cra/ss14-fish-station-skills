---
name: ss14-pvs-system
description: "PVS on the RobustToolbox commit Fish Station pins: chunks, ExpandPvsEvent, and PvsOverrideSystem force-send. Use when an entity is invisible to a client that should see it, or visible when it should not."
type: knowledge
lifecycle: active
---

# PVS

PVS is the server filter that decides which entities a session receives. Implementation is in RobustToolbox (submodule pin), not `Content.*`. Content code should prefer normal transforms; use force-send overrides sparingly.

## Timeless rules

1. Prefer normal parent/transform so nearby grid entities enter PVS naturally.
2. Use `AddForceSend` only for entities that must arrive when far; `RemoveForceSend` when the UI/session ends.
3. Re-read the Robust pin in `.gitmodules` before documenting chunk sizes or new PVS methods — do not hardcode `8`.
4. ObrNadzor does **not** station-wide `AddForceSend` for the eye — it moves the operator eye with mover relay (`ss14-obr-nadzor`).
5. `Filter.Pvs(...)` recipient sets are not override registrations.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Robust pin | `.gitmodules` → `RobustToolbox` commit SHA |
| Core PVS | `Robust.Server/GameStates/PvsSystem.cs` (+ Chunks / Overrides / Leave / Send / ToSendSet / Dirty partials) |
| Chunk size | `PvsSystem.ChunkSize` (= `ChunkEntitySystem.ChunkSize`); `GetChunkIndices` |
| Dirty buffer | `PvsSystem.DirtyBufferSize` |
| Expand | `ExpandPvsEvent` — temporary extra entities for a session |
| Force-send / overrides | `PvsOverrideSystem.cs` — `AddForceSend` / `RemoveForceSend` (global + session), session overrides |
| Debug | `pvs_override_info` command (confirm still present) |
| Content consumers | `rg Filter.Pvs\|AddForceSend Content.Server Content.Shared` |
| PG nearby range (diagnosis only) | `pg.nearby_player_range` on `FishCCVars` — not a PVS API |

## Public API (shape — re-read on pin)

```csharp
public void AddForceSend(EntityUid uid)
public void RemoveForceSend(EntityUid uid)
public void AddForceSend(EntityUid uid, ICommonSession session)
public void RemoveForceSend(EntityUid uid, ICommonSession session)
```

`ExpandPvsEvent(ICommonSession session, int mask)` — mask also affects global/session overrides for that expand. Subscribe for temporary extras; do not convert temporary expands into permanent overrides.

## MUST

1. Prefer transforms over force-send.
2. Pair every force-send with removal on session/UI end.
3. Re-verify APIs against the pinned Robust commit.

## MUST NOT

1. Calling `AddForceSend` on every mob on an expedition map.
2. Leaving session force-send after `EndSession`.
3. Copying `PvsSystem` into `Content.Server/_Fish` — partials are internal to the engine assembly.

## Related skills

- `ss14-netcode-system` — `Dirty` / networked fields
- `ss14-obr-nadzor` — eye relay vs force-send
- `ss14-surveillance` — camera viewers
- `ss14-prediction-system` — client visibility limits
- `ss14-npc-system` / `ss14-salvage` — vision scaling ≠ force-send
- `ss14-cvars-system` — `pg.*` vs networking
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent PVS APIs

## Antipatterns

- Assuming the client can query an entity that left PVS (local copy deleted).
- Using force-send as a substitute for parenting an eye correctly.
- Hardcoding chunk size `8` in content code.
