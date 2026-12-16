---
name: ss14-interaction-system
description: "Hands, verbs, and the Fish hand-offer path. Use when changing pickup, drop, Alt-click transfer, virtual items, or borg module hands."
type: knowledge
lifecycle: active
---

# Interaction, hands, and hand offer

Item transfer in Fish Station is not a new verb system. `HandOfferSystem` adds an `AlternativeVerb` on top of `SharedHandsSystem`. Rule file `.agents/rules/ss14-interaction-flow.md` still applies: verb → `Try` → `Can` → only `Do` mutates.

## Timeless rules

1. **One gate:** `CanHandOff` is the only transfer policy. `CanOffer`, `CanTake`, and `DoTake` must call it — especially immediately before `TryDrop`.
2. **Never probe with `TryDrop`.** On `VirtualItemComponent` it succeeds by deleting the item.
3. **Borg module contents** are a separate refusal via `IsBorgModuleContent` — do not assume `UnremoveableComponent`.
4. Only the offer `Target` may take; unequip clears the offer component.
5. New popups: `PopupEntity` (obsolete `PopupClient` / `PopupPredicted` stay obsolete until attributes disappear upstream).

## How to re-verify

| Role | Path / search |
| --- | --- |
| Offer system | `Content.Shared/_Fish/Hands/HandOfferSystem.cs` |
| Offer state | `Content.Shared/_Fish/Hands/HandOfferComponent.cs` |
| Borg block | `Content.Shared/_Fish/Silicons/Borgs/SharedBorgSystem.HandOffer.cs` — `IsBorgModuleContent` |
| Hands | `Content.Shared/Hands/EntitySystems/SharedHandsSystem.*.cs` |
| Virtual / unremoveable | `VirtualItemComponent`, `UnremoveableComponent` under Shared Inventory / Interaction |
| Tests | `Content.IntegrationTests/Tests/_Fish/Hands/HandOfferTest.cs` |
| Nadzor virtual hands | `ObrNadzorSystem.Takeover` — `AddVirtualItems` / `DeleteInHandsMatching` |

`HandOfferSystem` is `sealed partial` in `Content.Shared._Fish.Hands`. The borg partial keeps namespace `Content.Shared.Silicons.Borgs` because it extends `SharedBorgSystem`.

## Verb entry

`Initialize` subscribes to `GetVerbsEvent<AlternativeVerb>` on `HandsComponent` and to `DidUnequipHandEvent` on `HandOfferComponent`.

`OnGetVerbs` requires access, interact, and `User !=` the hands owner. Priority is a const on the system (search `VerbPriority`) so the Alt action sorts above other Alt verbs — read the const rather than hard-coding forever.

Two verbs, never both:

1. If `CanTake` → take verb → `TryTake`.
2. Else if `Using` set and `CanOffer` → give verb → `TryOffer`.

## Can / Try / Do (invariant shape)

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

`TryOffer` → `CanOffer` → `DoOffer` (write networked fields, `Dirty`, emote via `SharedChatSystem`). `CanTake` requires offer targeting the clicker, `CanHandOff` still true, and `CanPickupAnyHand`. `DoTake` re-checks `CanHandOff`, then `TryDrop(..., doDropInteraction: false)`; on failed pickup, return item to giver with `checkActionBlocker: false`. Unequip removes the component.

## Why the second CanHandOff exists

A check that only lives on the verb can go stale before the click handler runs, and a drop used as a probe destroys virtual items. `DoTake` repeats the gate immediately before `TryDrop`.

`IsBorgModuleContent` walks containers (depth capped in source) and installed-module / provided-hand id patterns — read the method; do not invent a second borg check.

## What this system does not do

- No `DoAfter` — transfer is instant after the verb.
- Cuff push interrupt is `DisarmedEvent` in `SharedCuffableSystem.Fish.cs`, not here.
- Does not spawn virtual items — ObrNadzor takeover does; those items must fail `CanHandOff`.
- Do not copy obsolete `PopupClient` from old wield snippets in interaction rules.

## Related skills


- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands
- `ss14-verbs` — AlternativeVerb / GetVerbsEvent
- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id
- `ss14-ipc-borg-modules` — FishIpcModuleHost vs BorgModule
- `ss14-wielding` — SharedWieldableSystem
- `ss14-storage` — storage insert vs hands / modules
- `ss14-bugfix-patterns` — merged fix shapes
- `ss14-obr-nadzor` — oversight console hub
- `ss14-examine` — ExamineSystemShared

## Antipatterns

- A second “can transfer” helper next to `CanHandOff`.
- Offering when the target is incapacitated.
- Setting `HandOfferComponent` without `Dirty`.
- Letting any bystander take the offer.
- Blocking only `VirtualItemComponent` and forgetting borg module contents.

## Tests to extend

Add a case next to existing methods in `HandOfferTest` when you add a new refusal. A normal item still has to pass a successful take contract.
