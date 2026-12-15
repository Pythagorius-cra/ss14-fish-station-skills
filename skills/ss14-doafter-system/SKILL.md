---
name: ss14-doafter-system
description: "DoAfter timed actions in SS14. Used for handcuffs, interactions, construction. Critical for interruptible actions."
type: knowledge
lifecycle: active
---

# DoAfter System

## Basics

- DoAfterArgs for duration, target, break conditions.
- StartDoAfter, CancelDoAfter.
- Events: DoAfterAttemptEvent, DoAfterEvent.

## Critical Patterns from PRs

- Handcuff breakout is a DoAfter.
- Successful push (DisarmedEvent.Handled) must cancel the DoAfter and reset progress.
- Always check if action should be interruptible.

## Prediction

DoAfters are predicted. Respect timing checks.

## Testing

Write tests that start DoAfter, then interrupt it, and assert cancellation.
