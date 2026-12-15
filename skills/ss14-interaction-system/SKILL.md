---
name: ss14-interaction-system
description: "Interaction system: hands, pickup, drop, use, offer, virtual items. Core for item handling and bugfixes."
type: knowledge
lifecycle: active
---

# Interaction System

## Key Classes

- SharedHandsSystem / HandsSystem
- InteractionSystem
- VirtualItemComponent, UnremoveableComponent
- DoAfter for timed actions

## Critical Patterns from PRs

- CanHandOff / CanOffer / CanTake must block:
  - VirtualItemComponent
  - UnremoveableComponent
  - Borg module contents / installed modules
- Single source of truth for "can transfer" checks.
- Push (DisarmedEvent) can interrupt DoAfters.

## Testing

Always write HandOffer-style tests covering virtual, unremoveable, and normal cases.
