---
name: ss14-interaction-system
description: "Hands, verbs, and the Fish hand-offer path. Use when changing pickup, drop, Alt-click transfer, virtual items, or borg module hands."
type: knowledge
lifecycle: active
---

# Interaction, hands, and hand offer

Item transfer in Fish Station is not a new verb system. `HandOfferSystem` adds an `AlternativeVerb` on top of `SharedHandsSystem`. The rule file `.agents/rules/ss14-interaction-flow.md` still applies: the verb handler calls `Try`, `Try` calls `Can`, and only `Do` mutates.

## Files

| Role | Path |
| --- | --- |
| Offer system | `Content.Shared/_Fish/Hands/HandOfferSystem.cs` |
| Offer state | `Content.Shared/_Fish/Hands/HandOfferComponent.cs` |
| Borg block | `Content.Shared/_Fish/Silicons/Borgs/SharedBorgSystem.HandOffer.cs` |
| Hands | `Content.Shared/Hands/EntitySystems/SharedHandsSystem.*.cs` |
| Interaction | `Content.Shared/Interaction/SharedInteractionSystem.cs` |
| Virtual item | `Content.Shared/Inventory/VirtualItem/VirtualItemComponent.cs` |
| Unremoveable | `Content.Shared/Interaction/Components/UnremoveableComponent.cs` |
| Tests | `Content.IntegrationTests/Tests/_Fish/Hands/HandOfferTest.cs` |

`HandOfferSystem` is `sealed partial` in namespace `Content.Shared._Fish.Hands`. The borg partial keeps namespace `Content.Shared.Silicons.Borgs` because it extends `SharedBorgSystem`.

## Verb entry

`Initialize` subscribes to `GetVerbsEvent<AlternativeVerb>` on `HandsComponent` and to `DidUnequipHandEvent` on `HandOfferComponent`.

`OnGetVerbs` returns unless `args.CanAccess`, `args.CanInteract`, and `args.User != ent.Owner`. Priority is the constant `HandOfferSystem.VerbPriority` (`10`), so this Alt action sorts above other Alt verbs.

Two verbs, never both:

1. If `CanTake(user, target, out offered)`, the verb text is `hand-offer-take-verb` and the act is `TryTake`.
2. Else if `args.Using` is set and `CanOffer(user, target, used)`, the verb text is `hand-offer-give-verb` and the act is `TryOffer`.

## Can / Try / Do

```csharp
public bool CanOffer(EntityUid user, EntityUid target, EntityUid item)
{
    return !_mobState.IsIncapacitated(target) && CanHandOff(user, item);
}

public bool CanHandOff(EntityUid holder, EntityUid item)
{
    if (HasComp<VirtualItemComponent>(item) || HasComp<UnremoveableComponent>(item))
        return false;

    if (_borg.IsBorgModuleContent(holder, item))
        return false;

    return _hands.CanDrop(holder, item);
}
```

`TryOffer` calls `CanOffer` and then `DoOffer`. `DoOffer` writes `HandOfferComponent.Item` and `Target`, calls `Dirty(user, offer)`, and sends an in-game emote with `SharedChatSystem.TrySendInGameICMessage` (`InGameICChatType.Emote`, `ChatTransmitRange.Normal`). The target name goes through `Identity.Entity`.

`CanTake` requires a `HandOfferComponent` whose `Target` is the clicker, `CanHandOff` still true, and `SharedHandsSystem.CanPickupAnyHand`. `DoTake` calls `CanHandOff` again, then `TryDrop(giver, item, doDropInteraction: false)`. If `TryPickupAnyHand` fails, it puts the item back with `TryPickupAnyHand(giver, item, checkActionBlocker: false)` and returns false. The component is not removed in `DoTake`. Unequip removes it.

## Why the second CanHandOff exists

`SharedHandsSystem.TryDrop` on a `VirtualItemComponent` succeeds by deleting the item. A check that only lives in the verb would be stale by the time the click handler runs, and a drop used as a probe would destroy the virtual item. `DoTake` repeats `CanHandOff` immediately before `TryDrop`.

`IsBorgModuleContent` walks containing containers up to depth 16 looking for `BorgModuleComponent`. It also treats an installed module entity as content when `module.InstalledEntity == holder`. Module-provided hands use the id `SharedBorgSystem` assigns in `ProvideItems`: `{NetEntity}-hand-{index}`. Those items are not given `UnremoveableComponent`.

## What this system does not do

- It does not start a `DoAfter`. The transfer is instant after the verb.
- It does not run the cuff push interrupt. That is `DisarmedEvent` in `SharedCuffableSystem.Fish.cs`.
- It does not spawn virtual items. ObrNadzor calls `AddVirtualItems` on the operator during takeover (`Content.Server/_Fish/ObrNadzor/ObrNadzorSystem.Takeover.cs`) and deletes them with `_virtualItem.DeleteInHandsMatching` when the session ends. Those items must fail `CanHandOff`.
- `PopupClient` in the wielding example inside `.agents/rules/ss14-interaction-flow.md` is obsolete. New popups in this area use `PopupEntity`, as `SpentCasingSystem.CancelPickup` does.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands
- `ss14-verbs` — AlternativeVerb / GetVerbsEvent
- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-wielding` — SharedWieldableSystem
- `ss14-storage` — storage insert vs hands / modules
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-examine` — ExamineSystemShared

## Antipatterns

- A second "can transfer" helper next to `CanHandOff`. `CanOffer`, `CanTake`, and `DoTake` must keep calling the same method.
- Offering when the target is incapacitated. `CanOffer` uses `MobStateSystem.IsIncapacitated`.
- Setting `HandOfferComponent` without `Dirty`. The fields are `[AutoNetworkedField]` on a `[NetworkedComponent]` with `[AutoGenerateComponentState]`.
- Letting any bystander take the offer. `CanTake` requires `offer.Target == user`.
- Blocking only `VirtualItemComponent` and forgetting borg module contents.

## Tests to extend

Add a case next to the four methods in `HandOfferTest` when you add a new refusal. The existing borg case spawns a module item and asserts it cannot be offered. A normal item still has to pass `OfferedItemIsTakenByTarget`.
