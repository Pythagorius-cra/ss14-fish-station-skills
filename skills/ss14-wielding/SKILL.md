---
name: ss14-wielding
description: "SharedWieldableSystem Try/Can split as the interaction rule's example, with current popup APIs. Use when a two-handed weapon changes."
type: knowledge
lifecycle: active
---

# Wielding

`Content.Shared/Wieldable/SharedWieldableSystem.cs` is the wield path. The server and client types are `Content.Server/Wieldable/WieldableSystem.cs` and `Content.Client/Wieldable/WieldableSystem.cs`.

`.agents/rules/ss14-interaction-flow.md` uses wielding as the example of `OnUseInHand` calling `TryWield`, which calls `CanWield`, which checks hands, `IsHolding`, and `CountFreeableHands` against `FreeHandsRequired`. That shape is the rule. The popup calls in that example use `PopupClient`, which `SharedPopupSystem` now marks obsolete. New code uses `PopupEntity`. The sound call `PlayPredicted` in that example is still the right predicted-audio shape.

Wielding is not a do-after unless the component you are editing adds one. Cuff breakout is a do-after. Do not reuse `UnCuffDoAfterEvent`.

`CanWield` must not change the component. `TryWield` sets the wielded state after the check. Other systems, including verbs, call `TryWield` rather than setting the bool.

## Related skills

- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands

## Antipatterns

- Copying `PopupClient` from the rule example.
- Wielding inside `CanHandOff`. An offer checks drop, virtual items, and borg contents. Wield state is the wield system.
- Requiring free hands by counting slots in the verb. `CountFreeableHands` is the existing helper the rule names.
