---
name: ss14-physics-system
description: "Physics, movement, collisions, pulling, pushing in SS14. Use when working on movement, combat interactions, or physics-related components."
type: knowledge
lifecycle: active
---

# Physics System

## Core Components

- PhysicsComponent / Fixtures for collision shapes.
- TransformComponent for position/rotation.
- Pullable / Puller for pulling mechanics.
- Mover / InputMover for player movement.

## Common Patterns

- Use SharedPhysicsSystem for queries.
- Prediction: movement is heavily predicted. Always check `_timing.IsFirstTimePredicted`.
- Push interactions (DisarmedEvent) used in handcuff breakout interrupts.
- Prefer EntityQueryEnumerator for hot paths over LINQ.

## Extending in _Fish

New physics behaviors go into Content.Shared/_Fish or Content.Server/_Fish.
Test with integration tests that check positions after ticks.

## From Real Code

Handcuff PR used push to cancel DoAfter. Always handle Handled flag on DisarmedEvent.
