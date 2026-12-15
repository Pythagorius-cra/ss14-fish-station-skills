---
name: ss14-verbs
description: "SharedVerbSystem and AlternativeVerb as HandOfferSystem adds it. Use when a right-click or alt-click verb is added."
type: knowledge
lifecycle: active
---

# Verbs

`Content.Shared/Verbs/SharedVerbSystem.cs` collects verbs. `HandOfferSystem` does not replace it. It subscribes to `GetVerbsEvent<AlternativeVerb>` on `HandsComponent`.

The handler returns unless `CanAccess`, `CanInteract`, and the user is not the target. It adds at most one verb. Priority is `HandOfferSystem.VerbPriority` (`10`). The act calls `TryTake` or `TryOffer`, which call `Can` again. The verb text is a loc id (`hand-offer-take-verb` or `hand-offer-give-verb`), not a hardcoded English string.

`ForceMakeGhostRoleVerbSystem` adds an admin verb. Admin verbs check `AdminFlags`. A gameplay verb does not.

Interaction verbs should call a `Try` method. The rule file forbids putting the whole action in the verb lambda. `HandOfferSystem` keeps the lambda to one call.

## Related skills

- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-examine` — ExamineSystemShared
- `ss14-ui-hud` — BUI, XAML, EUI

## Antipatterns

- Adding both the give and take verbs. The system returns after the take verb.
- Running `TryDrop` inside the verb before `CanHandOff`. That deletes virtual items.
- A verb priority of 10 on an unrelated Alt action that should not beat the offer. Pick a lower priority or a different verb type.
