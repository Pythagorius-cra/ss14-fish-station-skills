---
name: ss14-buckle
description: "SharedBuckleSystem and how buckling interacts with hands and do-afters. Use when a chair, bed, or strap changes."
type: knowledge
lifecycle: active
---

# Buckling

`Content.Shared/Buckle/SharedBuckleSystem.cs` straps an entity to a chair or bed. It is not pulling. Pulling is `Content.Shared/Movement/Pulling/Systems/PullingSystem.cs`.

Cuff breakout sets `BreakOnMove = true`. A buckle that moves the cuffed entity can cancel the bar because the do-after sees movement. Do not also cancel `SelfBreakoutDoAfter` from the buckle system. The do-after flag is the mechanism. The push interrupt is only for a handled `DisarmedEvent`.

Hand offers require the target to fail `MobStateSystem.IsIncapacitated` in `CanOffer`. Buckled is not incapacitated. A buckled player can still be offered an item if the other checks pass.

Beds used for surgery are the surgery BUI, not `SharedBuckleSystem` alone. See `ss14-medical`.

## Related skills

- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id

## Antipatterns

- Setting `Incapacitated` on buckle. That blocks `CanOffer` and other interactions that share the mob-state check.
- Using `PullingSystem` to implement a chair. The buckle component is the strap.
- Cancelling do-afters inside `SharedBuckleSystem` "to be safe". `BreakOnMove` already lists which bars care.
