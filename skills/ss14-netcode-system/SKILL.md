---
name: ss14-netcode-system
description: "NetworkedComponent, AutoNetworkedField, Dirty, and DirtyField as Fish systems use them. Use when a component field must reach the client."
type: knowledge
lifecycle: active
---

# Netcode

Fish does not wrap networking in a fork system. Fields replicate when the component is networked and something dirties them.

## Pattern from HandOffer

`Content.Shared/_Fish/Hands/HandOfferComponent.cs`:

```csharp
[RegisterComponent, NetworkedComponent, AutoGenerateComponentState]
[Access(typeof(HandOfferSystem))]
public sealed partial class HandOfferComponent : Component
{
    [AutoNetworkedField]
    public EntityUid Item;

    [AutoNetworkedField]
    public EntityUid Target;
}
```

`DoOffer` assigns both fields and calls `Dirty(user, offer)`. `[Access]` keeps other systems from writing the component. The client learns who may take the item because `Target` is networked. `CanTake` still re-checks `CanHandOff` because the offer can go stale.

`VirtualItemComponent` uses `[AutoGenerateComponentState(true)]` and `[DataField, AutoNetworkedField]` on `BlockingEntity`. `UnremoveableComponent` networks `DeleteOnDrop` the same way.

## DirtyField

`SharedGunSystem.SetCartridgeSpent` calls `DirtyField(uid, cartridge, nameof(CartridgeAmmoComponent.Spent))` before the assignment when `Spent` changes. That is a single-field dirty, not `Dirty` of the whole gun. The appearance data and `SpentAmmoChangedEvent` are separate from the network field.

## What is intentionally not networked

`SpentCasingComponent` has no `[NetworkedComponent]`. The server adds it and, once the casing is outside a container, adds `TimedDespawnComponent`. Clients do not need the timestamp. Do not network `SpentAt` just so a client UI can show a countdown unless a UI is actually being added.

`FishCVars.CasingDespawnSeconds` is `CVar.SERVERONLY`. The number is copied onto the component on the server.

## Net entities

Borg module hand ids use `GetNetEntity(moduleEnt)` in `SharedBorgSystem.IsBorgModuleContent`. The string is `{netEntity}-hand-{index}`. Do not format a raw `EntityUid` integer into that id. The uid is not stable across the network.

`ObrNadzorConsoleComponent.RemoteEntity` is stored with `GetNetEntity(eye)` in `TryStartTakeover`. The session later resolves that net id. Store `NetEntity` on networked components when the field has to round-trip. `HandOfferComponent` stores `EntityUid` because `[AutoNetworkedField]` on an entity uid is the generated-state form used in that file. Match the file you are editing.

## Events across the wire

`RaiseLocalEvent` stays on one side. `HTNSystem` uses `SubscribeNetworkEvent<RequestHTNMessage>` for the admin debug view and checks `AdminFlags.Debug` before adding the session to `_subscribers`. A new client-to-server message needs the same admin or gameplay check. Do not trust a client that says a cuff breakout finished. The server owns `TryStartDoAfter` and `Cancel`.

## Related skills

- `ss14-prediction-system` — IGameTiming, obsolete popups, predicted side effects
- `ss14-pvs-system` — PvsSystem, ExpandPvsEvent, AddForceSend
- `ss14-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do

## Antipatterns

- `Dirty` on a component that is not `[NetworkedComponent]`. It does not replicate.
- Forgetting `Dirty` after writing `[AutoNetworkedField]`s. `DoOffer` does both.
- Putting pause timestamps on a networked field and also using `[AutoPausedField]`. `SpentAt` is server-local and auto-paused.
- Building borg hand ids from `EntityUid` instead of `GetNetEntity`.
