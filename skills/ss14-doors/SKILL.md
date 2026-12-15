---
name: ss14-doors
description: "DoorSystem, bolts, and access checks. Use when an airlock, bolt, or prison door changes."
type: knowledge
lifecycle: active
---

# Doors and bolts

Shared door API is `SharedDoorSystem` (+ `.Bolts`). Access checks go through `HasAccess` → `AccessReaderSystem` (`ss14-access`). Bolts are not access. Transparent-tile shuttle blocking treats closed airlocks as dense blockers (`ss14-mapping`).

## Timeless rules

1. **Open/close through `TryOpen` / `TryClose` / `TryToggleDoor`** — honor access via `HasAccess` → `IsAllowed`.
2. **Bolts ≠ access.** Bolt helpers live on the Bolts partial (`SetBoltsDown` / `TrySetBoltDown` / `IsBolted`).
3. **Do not compare job prototype strings inside the door system** — jobs grant access tags (`ss14-access`).
4. **Prison / CC doors still need readers** — specialize prototypes, not a parallel door API.
5. **Prefer `PopupEntity`** on deny paths; obsolete `PopupClient` is forbidden.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Open/close/access | `Content.Shared/Doors/Systems/SharedDoorSystem.cs` |
| Bolts | `SharedDoorSystem.Bolts.cs` |
| Server door | `Content.Server/Doors/Systems/DoorSystem.cs` |
| Access | `AccessReaderSystem.IsAllowed` — `ss14-access` |
| Fish CC access protos | `Resources/Prototypes/_Fish/.../cc_obr_console_access.yml` |
| Prison cell doors | `PrisonCellDoorSystem` under `_Sunrise/CriminalRecords/` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Doors/Systems/SharedDoorSystem.cs` | Open/close/crush/access |
| `Content.Shared/Doors/Systems/SharedDoorSystem.Bolts.cs` | Bolt state |
| `Content.Server/Doors/Systems/DoorSystem.cs` | Server door |
| Airlock shared/server systems | Safety / bolted airlocks |
| Fish prison / CC doors | Access prototypes + readers (`ss14-access`, `ss14-criminal-records`) |

## Public API

```csharp
public bool SetState(EntityUid uid, DoorState state, DoorComponent? door = null)
public void Deny(EntityUid uid, DoorComponent? door = null, EntityUid? user = null, bool predicted = false)
public bool TryToggleDoor(EntityUid uid, DoorComponent? door = null, EntityUid? user = null, bool predicted = false)
public bool TryOpen(EntityUid uid, DoorComponent? door = null, EntityUid? user = null, bool predicted = false, bool quiet = false)
public bool CanOpen(EntityUid uid, DoorComponent? door = null, EntityUid? user = null, bool quiet = true)
public void StartOpening(EntityUid uid, DoorComponent? door = null, EntityUid? user = null, bool predicted = false)
public bool TryOpenAndBolt(EntityUid uid, DoorComponent? door = null, AirlockComponent? airlock = null)
public bool TryClose(EntityUid uid, DoorComponent? door = null, EntityUid? user = null, bool predicted = false)
public bool CanClose(EntityUid uid, DoorComponent? door = null, EntityUid? user = null, bool partial = false)
public void StartClosing(EntityUid uid, DoorComponent? door = null, EntityUid? user = null, bool predicted = false)
public void Crush(EntityUid uid, DoorComponent? door = null, PhysicsComponent? physics = null)
public IEnumerable<EntityUid> GetColliding(EntityUid uid, /* ... */)
public bool HasAccess(EntityUid uid, EntityUid? user = null, DoorComponent? door = null, AccessReaderComponent? access = null)
public void SetNextStateChange(EntityUid uid, TimeSpan? delay, DoorComponent? door = null)
```

Bolts:

```csharp
public void InitializeBolts()
public void SetBoltWireCut(Entity<DoorBoltComponent> ent, bool value)
public void UpdateBoltLightStatus(Entity<DoorBoltComponent> ent)
public bool GetBoltLightsVisible(Entity<DoorBoltComponent> ent)
public void SetBoltLightsEnabled(Entity<DoorBoltComponent> ent, bool value)
public void SetBoltsDown(Entity<DoorBoltComponent> ent, bool value, EntityUid? user = null, bool predicted = false)
public bool TrySetBoltDown(/* ... */)
public bool IsBolted(EntityUid uid, DoorBoltComponent? component = null)
```

## Fish-specific notes

Prison cell doors still need an access reader (`ss14-access`, `ss14-criminal-records`). Runic cult doors are Sunrise blood-cult structures (`ss14-blood-cult`) — do not treat them as vanilla airlocks. Wire panels use `ss14-wires`.

## MUST

1. Open/close via `TryOpen` / `TryClose` / `TryToggleDoor` after `CanOpen` / `CanClose`.
2. Bolts via `SetBoltsDown` / `TrySetBoltDown` / `IsBolted`.
3. Deny unauthorized opens with `Deny` / access failure paths, not silent no-ops.

## MUST NOT

1. Setting door visuals without `SetState`.
2. Using door crush as silent damage without `Crush`.
3. Opening bolted doors by skipping bolt checks.

## Related skills

- `ss14-access` — `IsAllowed` / tags
- `ss14-wires` — bolt wires / panels
- `ss14-device-linking` — door signals
- `ss14-atmos-system` — airtight doors
- `ss14-mapping` — shuttle blockers
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — bolts ≠ access

## Antipatterns

- Ignoring airlock safety (`SharedAirlockSystem.SetSafety`).
- Comparing job ids in the door system instead of access tags.
- Using obsolete `PopupClient` on deny; prefer `PopupEntity`.
