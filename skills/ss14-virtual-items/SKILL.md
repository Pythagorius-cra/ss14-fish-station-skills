---
name: ss14-virtual-items
description: "VirtualItemComponent and UnremoveableComponent as they block drops and Fish hand offers. Use when a hand slot is occupied by a proxy item, a borg module hand, or an ObrNadzor session."
type: knowledge
lifecycle: active
---

# Virtual items and unremoveable items

`VirtualItemComponent` is a real item entity that occupies a hand or inventory slot on behalf of another entity. It is not the admin virtual controller. That controller is a different pair of upstream skills (`ss14-virtual-controller-core` and `ss14-virtual-controller-api` inside the game repo) and is not this component.

## Components

`Content.Shared/Inventory/VirtualItem/VirtualItemComponent.cs`:

```csharp
[RegisterComponent]
[NetworkedComponent]
[AutoGenerateComponentState(true)]
public sealed partial class VirtualItemComponent : Component
{
    [DataField, AutoNetworkedField]
    public EntityUid BlockingEntity;
}
```

`BlockingEntity` is the entity that owns the block. The system that spawns the virtual item is `Content.Shared/Inventory/VirtualItem/SharedVirtualItemSystem.cs`.

`Content.Shared/Interaction/Components/UnremoveableComponent.cs`:

```csharp
[RegisterComponent, NetworkedComponent, AutoGenerateComponentState]
public sealed partial class UnremoveableComponent : Component
{
    [DataField, AutoNetworkedField]
    public bool DeleteOnDrop = true;
}
```

`DeleteOnDrop` deletes the item when it is removed from inventory, except items that were only inside an unremoveable container. Gibbing uses this. It does not by itself mark borg module hands.

## Hand offer

`HandOfferSystem.CanHandOff` rejects both components before it calls `SharedHandsSystem.CanDrop`. The comment in `Content.Shared/_Fish/Hands/HandOfferSystem.cs` states the failure mode: `TryDrop` of a virtual item returns true and deletes the item. Probing with `TryDrop` is not a check.

`DoTake` calls `CanHandOff` again immediately before `TryDrop(..., doDropInteraction: false)`. If the receiver cannot pick the item up, `DoTake` calls `TryPickupAnyHand` on the giver with `checkActionBlocker: false` so the item is not left on the floor.

Test: `VirtualAndUnremoveableItemsCannotBeHandedOff` in `Content.IntegrationTests/Tests/_Fish/Hands/HandOfferTest.cs`.

## Borg module hands are not virtual items

`SharedBorgSystem.IsBorgModuleContent` is the third refusal. A tool spawned into a borg hand by `ItemBorgModuleComponent` does not need `VirtualItemComponent` or `UnremoveableComponent` to be blocked. The hand id is `{GetNetEntity(moduleEnt)}-hand-{i}`. Test: `BorgModuleItemCannotBeHandedOff`.

IPC tool hands are a different mechanism. `FishIpcModuleToolHand` uses `FishIpcToolHandModule.toolPrototype: Omnitool`. Do not route that check through `IsBorgModuleContent` unless the item is actually inside a `BorgModuleComponent` container.

## ObrNadzor

Session overview: `ss14-obr-nadzor`. Why those items must fail hand-off: `ss14-interaction-system`. `Content.Server/_Fish/ObrNadzor/ObrNadzorSystem.Takeover.cs` calls `AddVirtualItems(actor, ent.Owner)` after the eye is spawned and the `ReleaseAction` is added. `EndSession` calls `_virtualItem.DeleteInHandsMatching(body, ent.Owner)` before it removes the eye relay. Those virtual items are why a nadzor operator must not be able to Alt-click the session token to another player.

The eye itself is `ObrNadzorEyeComponent` on `ent.Comp.RemoteEntityProto`, not a `VirtualItemComponent`.

## Related skills

- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-storage` — storage insert vs hands / modules
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes

## Antipatterns

- Using `TryDrop` or `CanDrop` alone as the transfer policy. Virtual items pass `TryDrop` by being deleted.
- Adding `UnremoveableComponent` to every borg hand item instead of calling `IsBorgModuleContent`. The merged fix deliberately did not do that, because module containers rely on whitelists.
- Forgetting `DeleteInHandsMatching` when ending a mode that called the virtual-item spawn. The nadzor session clears both the eye relay and the matching virtual items.
- Treating `DeleteOnDrop` as "cannot drop". The drop path can still delete the entity. `CanHandOff` refuses the transfer before that path runs.
