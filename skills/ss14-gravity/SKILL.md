---
name: ss14-gravity
description: "SharedGravitySystem and weightless do-after movement. Use when gravity generators or weightless break conditions change."
type: knowledge
lifecycle: active
---

# Gravity

`Content.Shared/Gravity/SharedGravitySystem.cs` is the content API. Do-after weightless motion is `DoAfterArgs.BreakOnWeightlessMove`, default `true`. Cuff breakout sets `BreakOnWeightlessMove = false` and `BreakOnMove = true`, with `MovementThreshold` left at the struct default `0.3f` because the cuff args do not assign it.

A gravity generator change that makes the station weightless will not, by itself, cancel cuff breakout. It will cancel do-afters that keep the default `BreakOnWeightlessMove`.

Shuttle FTL mass uses `PhysicsComponent.Mass` in `CanFTL`. Gravity does not change that mass check.

## Related skills

- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-shuttles` — CanFTL, docking, ObrCallSystem

## Antipatterns

- Cancelling every do-after from `SharedGravitySystem` when gravity drops. Each do-after already has the flag.
- Setting `BreakOnWeightlessMove` true on the cuff bar. The Fish args turned it off so weightless drift does not reset a 60 second breakout. `BreakOnMove` still cancels a real step.
