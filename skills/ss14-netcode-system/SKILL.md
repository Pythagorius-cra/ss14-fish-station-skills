---
name: ss14-netcode-system
description: "NetworkedComponent, AutoNetworkedField, Dirty, and DirtyField as Fish systems use them. Use when a component field must reach the client."
type: knowledge
lifecycle: active
---

# Netcode

Fish does not wrap networking in a fork system. Fields replicate when the component is `[NetworkedComponent]` and something dirties them. PVS still decides whether the entity exists on that client (`ss14-pvs-system`). Prediction timing is `ss14-prediction-system`.

## Source of truth

| Path | Role |
| --- | --- |
| Engine networked component attributes | `[NetworkedComponent]`, `[AutoGenerateComponentState]`, `[AutoNetworkedField]` |
| `Content.Shared/_Fish/Hands/HandOfferComponent.cs` | Canonical Dirty pattern |
| `Content.Shared` virtual item / unremoveable comps | Auto state examples |
| Gun cartridge spent path (`SharedGunSystem.SetCartridgeSpent`) | `DirtyField` example |
| `SpentCasingComponent` + `FishCVars.CasingDespawnSeconds` | Intentionally server-only |
| Borg hand id formatting (`SharedBorgSystem.IsBorgModuleContent`) | `GetNetEntity` |
| `ObrNadzorConsoleComponent.RemoteEntity` | NetEntity round-trip |
| `HTNSystem` + `RequestHTNMessage` | Network event + admin check |

## Public API

Patterns (not a single Fish wrapper type):

```csharp
[RegisterComponent, NetworkedComponent, AutoGenerateComponentState]
[Access(typeof(SomeSystem))]
public sealed partial class ExampleComponent : Component
{
    [AutoNetworkedField]
    public EntityUid SomeField;
}

// After mutation:
Dirty(uid, component);
// Or single field:
DirtyField(uid, component, nameof(ExampleComponent.SomeField));
```

HandOffer: `DoOffer` assigns `Item`/`Target` then `Dirty(user, offer)`. `[Access]` keeps other systems from writing. Client still re-checks `CanHandOff` because offers go stale.

`VirtualItemComponent` uses `[AutoGenerateComponentState(true)]` with `[DataField, AutoNetworkedField]` on `BlockingEntity`. `SetCartridgeSpent` calls `DirtyField` for `CartridgeAmmoComponent.Spent` when it changes.

Net entities: borg module hand ids use `GetNetEntity(moduleEnt)` → `{netEntity}-hand-{index}`. ObrNadzor stores `RemoteEntity` with `GetNetEntity(eye)` in `TryStartTakeover`. Match the file you edit: some comps store `EntityUid` under `[AutoNetworkedField]`; session round-trips often need `NetEntity`.

## Fish-specific notes

`SpentCasingComponent` has no `[NetworkedComponent]` — server adds it and `TimedDespawnComponent` outside containers. `FishCVars.CasingDespawnSeconds` is `CVar.SERVERONLY`; copy onto the component on the server. Do not network `SpentAt` unless a real client UI needs it. Network events: `RaiseLocalEvent` stays local; `SubscribeNetworkEvent` needs admin/gameplay checks (HTN debug uses `AdminFlags.Debug`). Server owns do-after start/cancel — do not trust client “breakout finished”.

## MUST

1. Mark networked comps and dirty after writing `[AutoNetworkedField]`s.
2. Use `GetNetEntity` for stable cross-wire entity ids in string keys / stored remote refs.
3. Authorize `SubscribeNetworkEvent` handlers (admin flags or gameplay validation).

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
- `ss14-bugfix-patterns` — HandOffer / cuff net shapes

## Antipatterns

- Forgetting `Dirty` after writing auto-networked fields.
- Putting pause timestamps on a networked field and also `[AutoPausedField]` incorrectly (`SpentAt` is server-local).
- Using obsolete `PopupClient` / `PopupPredicted` wrappers where `PopupEntity` is required.
