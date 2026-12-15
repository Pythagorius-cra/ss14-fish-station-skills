---
name: ss14-netcode-system
description: "NetworkedComponent, AutoNetworkedField, Dirty, and DirtyField as Fish systems use them. Use when a component field must reach the client."
type: knowledge
lifecycle: active
---

# Netcode

Fish does not wrap networking in a fork system. Fields replicate when the component is `[NetworkedComponent]` and something dirties them. PVS still decides whether the entity exists on that client (`ss14-pvs-system`). Prediction timing is `ss14-prediction-system`.

## Timeless rules

1. Mark networked comps; after writing `[AutoNetworkedField]`s call `Dirty` / `DirtyField`.
2. Use `GetNetEntity` for stable cross-wire entity ids in string keys / stored remote refs.
3. Authorize `SubscribeNetworkEvent` handlers (admin flags or gameplay validation).
4. Server-only data (e.g. spent casing despawn timestamps) stays off the wire unless a real client UI needs it.
5. Prefer `PopupEntity` over obsolete predicted popup wrappers where project rules require it.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Engine attributes | `[NetworkedComponent]`, `[AutoGenerateComponentState]`, `[AutoNetworkedField]` — confirm on the component you edit |
| Canonical Dirty example | `Content.Shared/_Fish/Hands/HandOfferComponent.cs` + `HandOfferSystem` `Dirty` after mutation |
| DirtyField example | `rg DirtyField Content.Shared/Weapons` / `SetCartridgeSpent` |
| Server-only casing | `SpentCasingComponent` — no `[NetworkedComponent]`; `FishCVars.CasingDespawnSeconds` is SERVERONLY |
| NetEntity keys | `IsBorgModuleContent` hand ids; ObrNadzor `RemoteEntity` |
| Network events | `RequestHTNMessage` + `AdminFlags.Debug` pattern |

## Pattern (not a Fish wrapper type)

```csharp
[RegisterComponent, NetworkedComponent, AutoGenerateComponentState]
[Access(typeof(SomeSystem))]
public sealed partial class ExampleComponent : Component
{
    [AutoNetworkedField]
    public EntityUid SomeField;
}

Dirty(uid, component);
DirtyField(uid, component, nameof(ExampleComponent.SomeField));
```

## MUST

1. Network + dirty after mutating auto fields.
2. `GetNetEntity` for cross-wire identity.
3. Authorize network event handlers.

## MUST NOT

1. Calling `Dirty` on a non-`[NetworkedComponent]` and expecting replication.
2. Building borg hand ids from raw `EntityUid` integers.
3. Trusting the client as authority for cuff breakout completion.

## Related skills

- `ss14-pvs-system` — visibility filter
- `ss14-prediction-system` — timing / predicted side effects
- `ss14-ecs-systems` — system order / `_Fish` partials
- `ss14-obr-nadzor` — NetEntity eye storage
- `ss14-doafter-system` — server-owned timers
- `ss14-cvars-system` — SERVERONLY CVars
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — networking myths

## Antipatterns

- Forgetting `Dirty` after writing auto-networked fields.
- Putting pause timestamps on a networked field incorrectly when they must stay server-local.
